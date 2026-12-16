"""Regression tests for the citation rotation and latest-paper skip guards."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update_citations as citations  # noqa: E402  (path set above)
import update_latest_papers as latest  # noqa: E402


class SelectTargetsTest(unittest.TestCase):
    def test_reserves_quota_for_unknown(self):
        known = [{"title": f"k{i}"} for i in range(250)]
        unknown = [{"title": f"u{i}"} for i in range(313)]
        targets = citations.select_targets(known, unknown, 250)
        self.assertEqual(len(targets), 250)
        self.assertEqual(sum(item["title"].startswith("u") for item in targets), 50)
        self.assertEqual(sum(item["title"].startswith("k") for item in targets), 200)

    def test_fills_budget_when_known_is_small(self):
        known = [{"title": "k"}]
        unknown = [{"title": f"u{i}"} for i in range(10)]
        targets = citations.select_targets(known, unknown, 5)
        self.assertEqual(len(targets), 5)
        self.assertEqual(targets[0]["title"], "k")

    def test_keeps_all_known_when_no_unknown(self):
        known = [{"title": f"k{i}"} for i in range(10)]
        self.assertEqual(citations.select_targets(known, [], 5), known[:5])


class HasPapersTest(unittest.TestCase):
    def test_missing_file_is_not_skip_eligible(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertFalse(latest.has_papers(Path(tmp) / "missing.md"))

    def test_zero_papers_is_not_skip_eligible(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "venue2027.md"
            path.write_text("# venue2027\n\n**Total Papers:** 0\n", encoding="utf-8")
            self.assertFalse(latest.has_papers(path))

    def test_populated_file_is_skip_eligible(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "venue2027.md"
            path.write_text("# venue2027\n\n**Total Papers:** 3\n", encoding="utf-8")
            self.assertTrue(latest.has_papers(path))


if __name__ == "__main__":
    unittest.main()
