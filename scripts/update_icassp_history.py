#!/usr/bin/env python3
"""Collect historical ICASSP editions from official indexes plus IEEE Xplore.

ICASSP 2024 still publishes a CMS accepted-paper list.  The 2025 edition does
not, but its public program app exposes the full presentation list.  Both
editions are published as IEEE Xplore proceedings, which supply authors,
affiliations, abstracts, and DOIs for the existing relevance/classification
pipeline.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update_2026_papers as papers  # noqa: E402  (path set above)
from update_conference_papers import (  # noqa: E402
    CANDIDATE_RE,
    fetch,
    load_overrides,
    markdown_for,
    strip_tags,
    update_readme,
)

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120 Safari/537.36"
)
CONFLUX_2025 = "https://icassp25.conflux.events/api/conflux/timeblocks"

PROCEEDINGS = {
    2024: {
        "source": "https://cmsworkshops.com/ICASSP2024/papers/accepted_papers.php",
        "discovery": "cms",
        "discovery_url": "https://cmsworkshops.com/ICASSP2024/papers/accepted_papers.php",
    },
    2025: {
        "source": "https://ieeexplore.ieee.org/xpl/conhome/10887540/proceeding",
        "discovery": "conflux",
        "discovery_url": CONFLUX_2025,
    },
}
TOTAL_RE = re.compile(r"\*\*Total Papers:\*\*\s*(\d+)")


def cms_titles(url: str) -> list[str]:
    soup = BeautifulSoup(fetch(url), "html.parser")
    table = soup.find("table")
    if table is None:
        raise RuntimeError(f"No accepted-paper table found at {url}")
    titles = []
    for row in table.find_all("tr")[1:]:
        cells = [cell.get_text(" ", strip=True) for cell in row.find_all("td")]
        if len(cells) >= 2 and cells[1]:
            titles.append(cells[1])
    return titles


def extract_conflux_titles(payload: dict) -> list[str]:
    """Walk a CONFlux program payload and return every paper title."""
    titles: list[str] = []

    def walk(node) -> None:
        if isinstance(node, dict):
            if isinstance(node.get("type"), dict) and node.get("name"):
                titles.append(strip_tags(node["name"]))
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(payload)
    return titles


def conflux_titles(url: str) -> list[str]:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=300) as response:
        return extract_conflux_titles(json.load(response))


def discover(year: int) -> list[str]:
    config = PROCEEDINGS[year]
    if config["discovery"] == "cms":
        return cms_titles(config["discovery_url"])
    if config["discovery"] == "conflux":
        return conflux_titles(config["discovery_url"])
    raise ValueError(f"Unknown discovery adapter {config['discovery']!r}")


def find_article(title: str, year: int) -> str | None:
    """Find the Xplore record for one accepted/program title."""
    for query in papers.ieee_query_variants(title):
        payload = {
            "queryText": query,
            "highlight": True,
            "returnFacets": ["ALL"],
            "returnType": "SEARCH",
            "matchPubs": True,
            "year": str(year),
            "rowsPerPage": "100",
        }
        try:
            data = papers.ieee_request(papers.IEEE_SEARCH_URL, payload)
        except RuntimeError:
            continue
        for record in data.get("records") or []:
            if (
                papers.title_key(record.get("articleTitle", "")) == papers.title_key(title)
                and f"ICASSP {year}" in (record.get("publicationTitle") or "")
                and str(record.get("publicationYear")) == str(year)
            ):
                return record.get("articleNumber")
        time.sleep(0.5)
    return None


def detail_paper(article: str, year: int, source_url: str) -> dict:
    detail = papers.ieee_request(papers.IEEE_DOCUMENT_URL.format(article=article))
    authors: list[str] = []
    first_affiliation = "N/A"
    for position, author in enumerate(detail.get("authors") or[]):
        if not isinstance(author, dict):
            continue
        name = (author.get("name") or "").strip()
        if name:
            authors.append(name)
        if position == 0:
            affiliations = author.get("affiliation") or []
            if affiliations:
                first_affiliation = affiliations[0]
    doi = papers.normalize_doi(detail.get("doi") or "")
    raw_title = re.sub(r"</?su[pb]>", "", detail.get("title") or "", flags=re.I)
    return {
        "venue": "ICASSP",
        "year": year,
        "title": strip_tags(raw_title),
        "authors": authors,
        "firstAuthorAffiliation": first_affiliation,
        "track": f"ICASSP {year}",
        "status": "Published",
        "doi": doi,
        "url": f"https://doi.org/{doi}" if doi else f"https://ieeexplore.ieee.org/document/{article}/",
        "officialSource": source_url,
        "abstractSource": f"https://ieeexplore.ieee.org/document/{article}/",
        "abstract": strip_tags(detail.get("abstract") or ""),
    }


def collect(year: int, overrides: dict) -> tuple[int, str, list[dict]]:
    source_url = PROCEEDINGS[year]["source"]
    titles = discover(year)
    candidates = {
        papers.title_key(title): title
        for title in titles
        if title and CANDIDATE_RE.search(title)
    }
    if not candidates:
        raise RuntimeError(f"No ICASSP {year} candidate papers found")
    collected: list[dict] = []
    for title in sorted(candidates.values(), key=str.lower):
        article = find_article(title, year)
        if article is None:
            print(f"warning: no IEEE Xplore record for ICASSP {year}: {title}", file=sys.stderr)
            continue
        try:
            paper = detail_paper(article, year, source_url)
        except RuntimeError as error:
            print(f"warning: {error} ({title})", file=sys.stderr)
            continue
        value = papers.eligible(paper, overrides)
        if value:
            collected.append(value)
        time.sleep(0.5)
    if not collected:
        raise RuntimeError(f"No ICASSP {year} papers could be resolved on IEEE Xplore")
    if len(collected) < len(candidates) // 2:
        raise RuntimeError(
            f"Resolved only {len(collected)} of {len(candidates)} ICASSP {year} candidates"
        )
    return len(titles), source_url, sorted(collected, key=lambda item: item["title"].lower())


def existing_counts() -> dict[int, int]:
    counts = {}
    for path in (ROOT / "Conference" / "ICASSP").glob("icassp20*.md"):
        match = re.search(r"20\d{2}", path.stem)
        total = TOTAL_RE.search(path.read_text(encoding="utf-8"))
        if match and total:
            counts[int(match.group())] = int(total.group(1))
    return counts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--years", nargs="+", type=int, default=[2024, 2025])
    args = parser.parse_args()
    overrides = load_overrides()

    counts = existing_counts()
    for year in sorted(set(args.years)):
        discovered, source_url, collected = collect(year, overrides)
        output = ROOT / "Conference" / "ICASSP" / f"icassp{year}.md"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(markdown_for("ICASSP", year, collected, source_url), encoding="utf-8")

        payload = {
            "eligibility": (
                "Official accepted-paper/program index plus IEEE Xplore proceedings; "
                "abstracts are used only for relevance and classification."
            ),
            "sources": [
                {"venue": "ICASSP", "year": year, "url": source_url, "paperCount": len(collected)}
            ],
            "papers": collected,
            "generatedAt": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
        }
        metadata = ROOT / "data" / f"conference_{year}.json"
        metadata.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        counts[year] = len(collected)
        print(
            f"ICASSP {year}: {len(collected)} papers from {discovered} program entries",
            flush=True,
        )

    update_readme(
        "ICASSP",
        [
            (year, counts[year], f"Conference/ICASSP/icassp{year}.md")
            for year in sorted(counts, reverse=True)
        ],
    )


if __name__ == "__main__":
    main()
