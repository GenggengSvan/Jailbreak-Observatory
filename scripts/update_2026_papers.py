#!/usr/bin/env python3
"""Collect 2026 published and officially accepted jailbreak papers.

Eligibility is established only by an official proceedings, accepted-papers,
or conference-program page. Abstracts enrich relevance scoring; arXiv alone is
never treated as evidence of acceptance.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from bs4 import BeautifulSoup

from update_conference_papers import (
    CANDIDATE_RE,
    apply_classification,
    crossref_author_metadata,
    fetch,
    load_overrides,
    markdown_for,
    normalize_doi,
    openalex_abstract,
    relevance,
    strip_tags,
)


ROOT = Path(__file__).resolve().parents[1]
YEAR = 2026
METADATA_PATH = ROOT / "data" / f"conference_{YEAR}.json"
IEEE_SEARCH_URL = "https://ieeexplore.ieee.org/rest/search"
IEEE_DOCUMENT_URL = "https://ieeexplore.ieee.org/rest/document/{article}/abstract"


def eligible(paper: dict, overrides: dict[str, dict[str, str]]) -> dict | None:
    title = re.sub(r"\s+", " ", html.unescape(paper["title"])).strip()
    abstract = re.sub(r"\s+", " ", html.unescape(paper.get("abstract", ""))).strip()
    if not CANDIDATE_RE.search(title):
        return None
    score, signals = relevance(title, abstract)
    if score < 5:
        return None
    paper.update(title=title, abstract=abstract, relevanceScore=score, relevanceSignals=signals)
    return apply_classification(paper, overrides)


def parallel_map(function, values: list, workers: int = 8) -> list:
    if not values:
        return []
    results = []
    failures = 0
    last_error: Exception | None = None
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(function, value): value for value in values}
        for future in as_completed(futures):
            try:
                value = future.result()
            except Exception as error:  # keep one transient page from aborting the full update
                failures += 1
                last_error = error
                print(f"warning: {futures[future]}: {error}", file=sys.stderr)
                continue
            if value:
                results.append(value)
    if failures == len(values):
        raise RuntimeError(f"All {len(values)} detail requests failed: {last_error}")
    return results


def collect_virtual(venue: str, index_url: str, overrides: dict) -> tuple[str, list[dict]]:
    soup = BeautifulSoup(fetch(index_url), "html.parser")
    poster_links = soup.select(f'a[href*="/virtual/{YEAR}/poster/"]')
    if not poster_links:
        raise RuntimeError(f"No {venue} {YEAR} poster entries found at {index_url}")
    candidates: dict[str, str] = {}
    for link in poster_links:
        title = link.get_text(" ", strip=True)
        if title and CANDIDATE_RE.search(title):
            candidates[urllib.parse.urljoin(index_url, link.get("href"))] = title

    def detail(item: tuple[str, str]) -> dict | None:
        url, fallback_title = item
        page = BeautifulSoup(fetch(url), "html.parser")
        metadata = {}
        for script in page.select('script[type="application/ld+json"]'):
            try:
                value = json.loads(script.string or "{}")
            except json.JSONDecodeError:
                continue
            records = value if isinstance(value, list) else [value]
            metadata = next((record for record in records if isinstance(record, dict) and record.get("name")), metadata)
        authors = []
        for author in metadata.get("author", []):
            name = author.get("name", "") if isinstance(author, dict) else str(author)
            if name:
                authors.append(name)
        abstract_node = page.select_one(".abstract-text-inner") or page.select_one(".abstract-section")
        paper = {
            "venue": venue,
            "year": YEAR,
            "title": metadata.get("name") or fallback_title,
            "authors": authors,
            "firstAuthorAffiliation": "N/A",
            "track": "Main Conference",
            "status": "Accepted",
            "doi": "",
            "url": url,
            "officialSource": index_url,
            "abstractSource": url,
            "abstract": abstract_node.get_text(" ", strip=True) if abstract_node else metadata.get("description", ""),
        }
        return eligible(paper, overrides)

    return index_url, sorted(parallel_map(detail, list(candidates.items())), key=lambda p: p["title"].lower())


def collect_anthology(venue: str, slug: str, volume_ids: set[str], findings_volume: str | None, overrides: dict) -> tuple[str, list[dict]]:
    """Collect an ACL-family venue from the ACL Anthology XML files.

    ``volume_ids`` selects the main proceedings volumes; ``findings_volume``
    pulls the matching Finding volume from the shared ``<year>.findings.xml``
    file, which is keyed by conference (e.g. ``emnlp``, ``naacl``) rather than
    stored next to the main proceedings file.
    """
    base = "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml"
    source_url = f"{base}/{YEAR}.{slug}.xml"
    root = ET.fromstring(fetch(source_url))
    papers: list[dict] = []
    paper_count = 0

    def add_papers(volume, track: str, origin: str, anthology_prefix: str) -> None:
        nonlocal paper_count
        for node in volume.findall("paper"):
            paper_count += 1
            title_node = node.find("title")
            if title_node is None:
                continue
            title = "".join(title_node.itertext())
            if not CANDIDATE_RE.search(title):
                continue
            raw_url = (node.findtext("url") or "").strip()
            anthology_id = raw_url if raw_url and "://" not in raw_url else f"{anthology_prefix}.{node.get('id')}"
            authors = []
            first_affiliation = "N/A"
            for author in node.findall("author"):
                name = " ".join(filter(None, [author.findtext("first"), author.findtext("last")])).strip()
                if name:
                    authors.append(name)
                if first_affiliation == "N/A" and author.findtext("affiliation"):
                    first_affiliation = author.findtext("affiliation").strip()
            doi = normalize_doi(node.findtext("doi") or "")
            paper = {
                "venue": venue, "year": YEAR, "title": title, "authors": authors,
                "firstAuthorAffiliation": first_affiliation, "track": track, "status": "Published",
                "doi": doi, "url": f"https://aclanthology.org/{anthology_id}/",
                "officialSource": origin, "abstractSource": origin,
                "abstract": node.findtext("abstract") or "",
            }
            value = eligible(paper, overrides)
            if value:
                papers.append(value)

    for volume in root.findall("volume"):
        volume_id = volume.get("id", "")
        if volume_id in volume_ids:
            add_papers(volume, f"{venue} {YEAR} {volume_id.title()}", source_url, f"{YEAR}.{slug}-{volume_id}")

    if findings_volume:
        findings_url = f"{base}/{YEAR}.findings.xml"
        try:
            findings_root = ET.fromstring(fetch(findings_url))
        except RuntimeError as error:
            if "HTTP 404" not in str(error):
                raise
        else:
            for volume in findings_root.findall("volume"):
                if volume.get("id", "") == findings_volume:
                    add_papers(volume, f"{venue} {YEAR} Findings", findings_url, f"{YEAR}.findings-{findings_volume}")

    if paper_count == 0:
        raise RuntimeError(f"No {venue} {YEAR} papers found at {source_url}")
    return source_url, sorted(papers, key=lambda p: p["title"].lower())


def collect_acl(overrides: dict) -> tuple[str, list[dict]]:
    return collect_anthology("ACL", "acl", {"long", "short", "industry"}, None, overrides)


def collect_emnlp(overrides: dict) -> tuple[str, list[dict]]:
    return collect_anthology("EMNLP", "emnlp", {"main", "industry"}, "emnlp", overrides)


def collect_naacl(overrides: dict) -> tuple[str, list[dict]]:
    return collect_anthology("NAACL", "naacl", {"long", "short", "industry"}, "naacl", overrides)


def crossref_items(container: str) -> list[dict]:
    exact: list[dict] = []
    offset = 0
    total = None
    base_url = (
        "https://api.crossref.org/journals/2374-3468/works"
        if container == "Proceedings of the AAAI Conference on Artificial Intelligence"
        else "https://api.crossref.org/works"
    )
    while total is None or offset < total:
        params = urllib.parse.urlencode({
            "query.container-title": container,
            "filter": f"from-pub-date:{YEAR}-01-01,until-pub-date:{YEAR}-12-31",
            "rows": 1000,
            "offset": offset,
            "mailto": "research@example.com",
        })
        message = json.loads(fetch(f"{base_url}?{params}"))["message"]
        batch = message.get("items", [])
        total = min(int(message.get("total-results", 0)), 10000 if "journals/" in base_url else 2000)
        exact.extend(item for item in batch if html.unescape((item.get("container-title") or [""])[0]) == container)
        if not batch:
            break
        offset += len(batch)
        time.sleep(0.2)
    return list({normalize_doi(item.get("DOI", "")): item for item in exact}.values())


def collect_crossref(venue: str, container: str, source_url: str, overrides: dict) -> tuple[str, list[dict]]:
    items = crossref_items(container)
    if not items:
        raise RuntimeError(f"No Crossref proceedings entries found for {venue} {YEAR} ({container})")
    candidates = [
        item for item in items
        if CANDIDATE_RE.search(strip_tags((item.get("title") or [""])[0]))
    ]

    def detail(item: dict) -> dict | None:
        title = strip_tags((item.get("title") or [""])[0])
        doi = normalize_doi(item.get("DOI", ""))
        abstract = strip_tags(item.get("abstract", "")) or openalex_abstract(doi)
        bibliography = crossref_author_metadata(item)
        paper = {
            "venue": venue, "year": YEAR, "title": title,
            "authors": bibliography.get("authors", []),
            "firstAuthorAffiliation": bibliography.get("firstAuthorAffiliation", "N/A"),
            "track": container, "status": "Published", "doi": doi,
            "url": f"https://doi.org/{doi}", "officialSource": source_url,
            "abstractSource": f"https://api.openalex.org/works/https://doi.org/{doi}",
            "abstract": abstract,
        }
        return eligible(paper, overrides)

    return source_url, sorted(parallel_map(detail, candidates, workers=6), key=lambda p: p["title"].lower())


def ieee_request(url: str, payload: dict | None = None, attempts: int = 3) -> dict:
    """Query the public IEEE Xplore JSON endpoints used by the conference site."""
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
    }
    data = None
    if payload is None:
        headers["Referer"] = "https://ieeexplore.ieee.org/"
    else:
        data = json.dumps(payload).encode("utf-8")
        headers.update({
            "Content-Type": "application/json",
            "Origin": "https://ieeexplore.ieee.org",
            "Referer": "https://ieeexplore.ieee.org/search/searchresult.jsp",
        })
    request = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    last_error: Exception | None = None
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                return json.loads(response.read().decode("utf-8", errors="replace"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            last_error = error
            if attempt + 1 < attempts:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Unable to query IEEE Xplore {url}: {last_error}")


def title_key(value: str) -> str:
    value = strip_tags(value).replace("²", "2").replace("³", "3").replace("¹", "1")
    return re.sub(r"[^a-z0-9]+", "", value.lower())


def ieee_query_variants(title: str) -> list[str]:
    """Build search phrases for IEEE Xplore.

    Xplore's search endpoint ranks short, distinctive phrases far more reliably
    than the full title, so prefer a long-word window before the literal title.
    """
    words = re.sub(r"[^\w\s-]", " ", strip_tags(title)).split()
    variants: list[str] = []
    if len(words) >= 6:
        windows = [" ".join(words[index:index + 6]) for index in range(len(words) - 5)]
        variants.append(max(windows, key=lambda window: sum(len(word) for word in window.split())))
    if len(words) >= 8:
        variants.append(" ".join(words[:8]))
    variants.append(" ".join(words))
    variants.extend(" ".join(words[index:index + 5]) for index in range(min(len(words) - 4, 6)))
    unique: list[str] = []
    for variant in variants:
        if variant and variant not in unique:
            unique.append(variant)
    return unique


def ieee_icassp_article(title: str) -> str | None:
    """Find the ICASSP Xplore record for an accepted-paper title."""
    for query in ieee_query_variants(title):
        try:
            payload = ieee_request(IEEE_SEARCH_URL, {
                "queryText": query, "highlight": True, "returnFacets": ["ALL"], "returnType": "SEARCH",
                "matchPubs": True, "year": str(YEAR), "rowsPerPage": "100",
            })
        except RuntimeError:
            continue
        for record in payload.get("records") or []:
            if (
                title_key(record.get("articleTitle", "")) == title_key(title)
                and f"ICASSP {YEAR}" in (record.get("publicationTitle") or "")
                and str(record.get("publicationYear")) == str(YEAR)
            ):
                return record.get("articleNumber")
        time.sleep(0.5)
    return None


def collect_icassp(overrides: dict) -> tuple[str, list[dict]]:
    """Collect ICASSP papers from the official accepted list plus Xplore metadata."""
    source_url = f"https://cmsworkshops.com/ICASSP{YEAR}/papers/accepted_papers.php"
    soup = BeautifulSoup(fetch(source_url), "html.parser")
    table = soup.find("table")
    if table is None:
        raise RuntimeError(f"No ICASSP {YEAR} accepted-paper table found at {source_url}")
    candidates: dict[str, str] = {}
    for row in table.find_all("tr")[1:]:
        cells = [cell.get_text(" ", strip=True) for cell in row.find_all("td")]
        if len(cells) >= 2:
            title = html.unescape(cells[1]).strip()
            if title and CANDIDATE_RE.search(title):
                candidates.setdefault(title_key(title), title)
    if not candidates:
        raise RuntimeError(f"No ICASSP {YEAR} candidate papers found at {source_url}")

    papers = []
    for title in sorted(candidates.values(), key=str.lower):
        article = ieee_icassp_article(title)
        if article is None:
            print(f"warning: no IEEE Xplore record found for ICASSP {YEAR}: {title}", file=sys.stderr)
            continue
        try:
            detail = ieee_request(IEEE_DOCUMENT_URL.format(article=article))
        except RuntimeError as error:
            print(f"warning: {error} ({title})", file=sys.stderr)
            continue
        authors = []
        first_affiliation = "N/A"
        for position, author in enumerate(detail.get("authors") or []):
            if not isinstance(author, dict):
                continue
            name = (author.get("name") or "").strip()
            if name:
                authors.append(name)
            if position == 0:
                affiliations = author.get("affiliation") or []
                if affiliations:
                    first_affiliation = affiliations[0]
        doi = normalize_doi(detail.get("doi") or "")
        raw_title = re.sub(r"</?su[pb]>", "", detail.get("title") or title, flags=re.I)
        paper = {
            "venue": "ICASSP", "year": YEAR,
            "title": strip_tags(raw_title),
            "authors": authors,
            "firstAuthorAffiliation": first_affiliation,
            "track": f"ICASSP {YEAR}", "status": "Published", "doi": doi,
            "url": f"https://doi.org/{doi}" if doi else f"https://ieeexplore.ieee.org/document/{article}/",
            "officialSource": source_url,
            "abstractSource": f"https://ieeexplore.ieee.org/document/{article}/",
            "abstract": strip_tags(detail.get("abstract") or ""),
        }
        value = eligible(paper, overrides)
        if value:
            papers.append(value)
        time.sleep(0.5)

    if not papers:
        raise RuntimeError(f"No ICASSP {YEAR} papers could be resolved on IEEE Xplore")
    if len(papers) < len(candidates) // 2:
        raise RuntimeError(
            f"Resolved only {len(papers)} of {len(candidates)} ICASSP {YEAR} candidates on IEEE Xplore"
        )
    return source_url, sorted(papers, key=lambda paper: paper["title"].lower())


def collect_ccs(overrides: dict) -> tuple[str, list[dict]]:
    """Parse CCS's official accepted-paper table before Crossref indexing."""
    source_url = f"https://www.sigsac.org/ccs/CCS{YEAR}/program/accepted-papers.html"
    soup = BeautifulSoup(fetch(source_url), "html.parser")
    rows = soup.select("table.accepted-papers-table tr")
    if not rows:
        raise RuntimeError(f"No CCS {YEAR} accepted-paper rows found at {source_url}")
    papers = []
    for row in rows:
        cells = row.find_all("td", recursive=False)
        if len(cells) < 2:
            continue
        title = cells[0].get_text(" ", strip=True)
        if not title or not CANDIDATE_RE.search(title):
            continue
        author_lines = [line.strip() for line in cells[1].stripped_strings if line.strip()]
        first_affiliation = "N/A"
        if author_lines:
            affiliation = re.search(r"\(([^()]*)\)\s*$", author_lines[0])
            if affiliation:
                first_affiliation = affiliation.group(1).strip()
        paper = {
            "venue": "CCS", "year": YEAR, "title": title,
            "authors": author_lines, "firstAuthorAffiliation": first_affiliation,
            "track": "Accepted Papers", "status": "Accepted", "doi": "",
            "url": source_url, "officialSource": source_url,
            "abstractSource": source_url, "abstract": "",
        }
        value = eligible(paper, overrides)
        if value:
            papers.append(value)
    return source_url, sorted(papers, key=lambda p: p["title"].lower())


def walk_named_records(value):
    if isinstance(value, dict):
        if value.get("name") and value.get("desc") and value.get("tracks"):
            yield value
        for child in value.values():
            yield from walk_named_records(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_named_records(child)


def collect_kdd(overrides: dict) -> tuple[str, list[dict]]:
    if YEAR != 2026:
        raise RuntimeError("KDD's event API ID is not configured for this year")
    source_url = f"https://kdd{YEAR}.kdd.org/full-program/"
    api_url = (
        "https://whova.com/xems/apis/event_webpage/agenda/public/get_agendas/"
        "?event_id=As22EvgjdjIC7XoLbAG4Y41bA2JQnxLAEK-iJyT4y1Y%3D"
    )
    agenda_items = list(walk_named_records(json.loads(fetch(api_url))))
    if not agenda_items:
        raise RuntimeError(f"No KDD {YEAR} program entries found at {source_url}")
    records = {}
    for item in agenda_items:
        title = html.unescape(item["name"]).strip()
        doi_match = re.search(r"doi\.org/(10\.[^/\s<]+/[^\s<]+)", item.get("desc", ""), re.I)
        tracks = [track.get("name", "") for track in item.get("tracks", [])]
        if doi_match and CANDIDATE_RE.search(title) and any("Track" in track for track in tracks):
            records[normalize_doi(doi_match.group(1).rstrip("/"))] = (title, ", ".join(tracks))

    def detail(item: tuple[str, tuple[str, str]]) -> dict | None:
        doi, (title, track) = item
        published = True
        try:
            bibliography = crossref_author_metadata(json.loads(fetch(f"https://api.crossref.org/works/{doi}"))["message"])
        except Exception:
            bibliography = {}
            published = False
        paper = {
            "venue": "KDD", "year": YEAR, "title": title,
            "authors": bibliography.get("authors", []),
            "firstAuthorAffiliation": bibliography.get("firstAuthorAffiliation", "N/A"),
            "track": track, "status": "Published" if published else "Accepted", "doi": doi,
            "url": f"https://doi.org/{doi}", "officialSource": source_url,
            "abstractSource": f"https://api.openalex.org/works/https://doi.org/{doi}",
            "abstract": openalex_abstract(doi),
        }
        return eligible(paper, overrides)

    return source_url, sorted(parallel_map(detail, list(records.items()), workers=6), key=lambda p: p["title"].lower())


def collect_ijcai(overrides: dict) -> tuple[str, list[dict]]:
    source_url = f"https://{YEAR}.ijcai.org/accepted-papers/"
    soup = BeautifulSoup(fetch(source_url), "html.parser")
    nodes = soup.select("li.ij-paper")
    if not nodes:
        raise RuntimeError(f"No IJCAI {YEAR} paper entries found at {source_url}")
    papers = []
    for node in nodes:
        title_node = node.select_one(".ij-ptitle")
        if not title_node:
            continue
        title = title_node.get_text(" ", strip=True)
        if not CANDIDATE_RE.search(title):
            continue
        abstract_node = node.select_one(".ij-abs")
        abstract = abstract_node.get_text(" ", strip=True).removeprefix("Toggle abstract") if abstract_node else ""
        paper = {
            "venue": "IJCAI", "year": YEAR, "title": title,
            "authors": [x.get_text(" ", strip=True) for x in node.select(".ij-author")],
            "firstAuthorAffiliation": "N/A", "track": "Main Conference", "status": "Accepted",
            "doi": "", "url": source_url, "officialSource": source_url,
            "abstractSource": source_url, "abstract": abstract,
        }
        value = eligible(paper, overrides)
        if value:
            papers.append(value)
    return source_url, sorted(papers, key=lambda p: p["title"].lower())


def collect_usenix(overrides: dict) -> tuple[str, list[dict]]:
    source_url = f"https://www.usenix.org/conference/usenixsecurity{str(YEAR)[-2:]}/technical-sessions"
    soup = BeautifulSoup(fetch(source_url), "html.parser")
    paper_links = soup.select("article.node-paper h2 a")
    if not paper_links:
        raise RuntimeError(f"No USENIX Security {YEAR} paper entries found at {source_url}")
    links = {}
    for link in paper_links:
        title = link.get_text(" ", strip=True)
        if CANDIDATE_RE.search(title):
            links[urllib.parse.urljoin(source_url, link.get("href"))] = title

    def detail(item: tuple[str, str]) -> dict | None:
        url, fallback_title = item
        page = BeautifulSoup(fetch(url), "html.parser")
        title_node = page.select_one("h1.page-title") or page.select_one("h1")
        abstract_node = page.select_one(".field-name-field-paper-description-long") or page.select_one(".field-name-field-paper-description")
        authors_node = page.select_one(".field-name-field-paper-people-text")
        author_text = authors_node.get_text(" ", strip=True) if authors_node else ""
        paper = {
            "venue": "USENIX Security", "year": YEAR,
            "title": title_node.get_text(" ", strip=True) if title_node else fallback_title,
            "authors": [part.strip() for part in re.split(r",|\band\b", author_text) if part.strip()],
            "firstAuthorAffiliation": "N/A", "track": "Technical Sessions", "status": "Accepted",
            "doi": "", "url": url, "officialSource": source_url,
            "abstractSource": url, "abstract": abstract_node.get_text(" ", strip=True) if abstract_node else "",
        }
        return eligible(paper, overrides)

    return source_url, sorted(parallel_map(detail, list(links.items())), key=lambda p: p["title"].lower())


def collect_ndss(overrides: dict) -> tuple[str, list[dict]]:
    source_url = f"https://www.ndss-symposium.org/ndss{YEAR}/accepted-papers/"
    soup = BeautifulSoup(fetch(source_url), "html.parser")
    title_links = soup.select("h2.pt-cv-title a")
    if not title_links:
        raise RuntimeError(f"No NDSS {YEAR} paper entries found at {source_url}")
    links = {
        link.get("href"): link.get_text(" ", strip=True)
        for link in title_links
        if CANDIDATE_RE.search(link.get_text(" ", strip=True))
    }

    def detail(item: tuple[str, str]) -> dict | None:
        url, fallback_title = item
        page = BeautifulSoup(fetch(url), "html.parser")
        title_node = page.select_one("h1.entry-title")
        data = page.select_one(".paper-data")
        paragraphs = [p.get_text(" ", strip=True) for p in data.find_all("p", recursive=False)] if data else []
        authors = paragraphs[0] if paragraphs else ""
        abstract = " ".join(paragraphs[1:]) if len(paragraphs) > 1 else ""
        paper = {
            "venue": "NDSS", "year": YEAR,
            "title": title_node.get_text(" ", strip=True) if title_node else fallback_title,
            "authors": [part.strip() for part in re.split(r"\),\s*|,\s*(?=[A-Z][a-z]+\s)", authors) if part.strip()],
            "firstAuthorAffiliation": "N/A", "track": "Accepted Papers", "status": "Accepted",
            "doi": "", "url": url, "officialSource": source_url,
            "abstractSource": url, "abstract": abstract,
        }
        return eligible(paper, overrides)

    return source_url, sorted(parallel_map(detail, list(links.items())), key=lambda p: p["title"].lower())


def upsert_readme(venue: str, count: int, relative_path: str) -> None:
    path = ROOT / "README.md"
    content = path.read_text(encoding="utf-8")
    block_pattern = re.compile(
        rf"<tr><td[^>]*><strong>{re.escape(venue)}</strong></td>.*?</tr>"
        rf"(?:\n<tr><td style='text-align:center'>.*?</tr>)*", re.I | re.S,
    )
    match = block_pattern.search(content)
    records = {YEAR: (relative_path, count)}
    if match:
        for year, href, old_count in re.findall(
            r"<td style='text-align:center'>(20\d{2})</td><td><a href='([^']+)'[^>]*>.*?</a></td>"
            r"<td style='text-align:center'>(\d+)</td>", match.group(0), re.S,
        ):
            records.setdefault(int(year), (href, int(old_count)))
    rows = []
    ordered = sorted(records.items(), reverse=True)
    for index, (year, (href, paper_count)) in enumerate(ordered):
        prefix = (
            f"<tr><td style='text-align:center;vertical-align:middle' rowspan='{len(ordered)}'><strong>{venue}</strong></td>"
            if index == 0 else "<tr>"
        )
        rows.append(
            f"{prefix}<td style='text-align:center'>{year}</td><td><a href='{href}'>{venue}{year}</a></td>"
            f"<td style='text-align:center'>{paper_count}</td></tr>"
        )
    replacement = "\n".join(rows)
    if match:
        content = content[:match.start()] + replacement + content[match.end():]
    else:
        content = content.replace("</table>", replacement + "\n</table>", 1)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    global YEAR, METADATA_PATH
    parser = argparse.ArgumentParser()
    parser.add_argument("--venues", nargs="+", help="Update only these venues and preserve other records")
    parser.add_argument("--year", type=int, default=YEAR, help="Conference edition year to collect")
    args = parser.parse_args()
    YEAR = args.year
    METADATA_PATH = ROOT / "data" / f"conference_{YEAR}.json"
    overrides = load_overrides()
    collectors = [
        ("ICLR", lambda: collect_virtual("ICLR", f"https://iclr.cc/virtual/{YEAR}/papers.html?filter=titles", overrides)),
        ("ICML", lambda: collect_virtual("ICML", f"https://icml.cc/virtual/{YEAR}/papers.html?filter=titles", overrides)),
        ("NIPS", lambda: collect_virtual("NIPS", f"https://neurips.cc/virtual/{YEAR}/papers.html?filter=titles", overrides)),
        ("AAAI", lambda: collect_crossref("AAAI", "Proceedings of the AAAI Conference on Artificial Intelligence", "https://ojs.aaai.org/index.php/AAAI/", overrides)),
        ("ACL", lambda: collect_acl(overrides)),
        ("EMNLP", lambda: collect_emnlp(overrides)),
        ("NAACL", lambda: collect_naacl(overrides)),
        ("WWW", lambda: collect_crossref("WWW", f"Proceedings of the ACM Web Conference {YEAR}", f"https://www{YEAR}.thewebconf.org/accepted/research-tracks.html", overrides)),
        ("SP", lambda: collect_crossref("SP", f"{YEAR} IEEE Symposium on Security and Privacy (SP)", f"https://sp{YEAR}.ieee-security.org/accepted-papers.html", overrides)),
        ("ICASSP", lambda: collect_icassp(overrides)),
        ("CCS", lambda: collect_ccs(overrides)),
        ("NDSS", lambda: collect_ndss(overrides)),
        ("KDD", lambda: collect_kdd(overrides)),
        ("IJCAI", lambda: collect_ijcai(overrides)),
        ("USENIX Security", lambda: collect_usenix(overrides)),
    ]
    selected = set(args.venues or [venue for venue, _ in collectors])
    unknown = selected - {venue for venue, _ in collectors}
    if unknown:
        parser.error("unknown venues: " + ", ".join(sorted(unknown)))
    old = json.loads(METADATA_PATH.read_text()) if METADATA_PATH.exists() else {}
    all_papers = [paper for paper in old.get("papers", []) if paper.get("venue") not in selected]
    sources = [source for source in old.get("sources", []) if source.get("venue") not in selected]
    for venue, collector in collectors:
        if venue not in selected:
            continue
        source_url, papers = collector()
        output = ROOT / "Conference" / venue / f"{venue.lower().replace(' ', '')}{YEAR}.md"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(markdown_for(venue, YEAR, papers, source_url).replace("official proceedings", "official proceedings / accepted-paper index"), encoding="utf-8")
        upsert_readme(venue, len(papers), str(output.relative_to(ROOT)))
        sources.append({"venue": venue, "year": YEAR, "url": source_url, "paperCount": len(papers)})
        all_papers.extend(papers)
        print(f"{venue} {YEAR}: wrote {len(papers)} papers to {output.relative_to(ROOT)}")

    payload = {
        "eligibility": "Official proceedings, accepted-paper index, or conference program; preprints alone are excluded.",
        "statusSemantics": {"Published": "Formal proceedings/DOI record", "Accepted": "Official acceptance/program page"},
        "sources": sources,
        "papers": all_papers,
    }
    comparable = {key: old.get(key) for key in payload}
    payload["generatedAt"] = (
        old.get("generatedAt") if comparable == payload and old.get("generatedAt")
        else dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    )
    METADATA_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(all_papers)} accepted/published {YEAR} papers to {METADATA_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
