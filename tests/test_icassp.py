"""Regression tests for the ICASSP collector and its metadata matching."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update_2026_papers as papers  # noqa: E402  (path set above)
from update_conference_papers import classify  # noqa: E402


class IeeeTitleMatchingTest(unittest.TestCase):
    def test_title_key_ignores_html_and_superscripts(self):
        self.assertEqual(
            papers.title_key("IPI<sup>2</sup>: Mitigating Indirect Prompt Injections"),
            papers.title_key("IPI²: Mitigating Indirect Prompt Injections"),
        )

    def test_query_variants_prefer_distinctive_phrase(self):
        variants = papers.ieee_query_variants(
            "LLMS DO NOT ALWAYS SAY NO: A PARALLEL MULTI-AGENT JAILBREAK FRAMEWORK "
            "VIA PROBABILISTIC VULNERABILITY"
        )
        self.assertTrue(any("MULTI-AGENT JAILBREAK FRAMEWORK" in variant for variant in variants))


class IcasspClassificationTest(unittest.TestCase):
    def test_plural_defenses_against_are_not_attacks(self):
        self.assertEqual(
            classify("Robust In-context Defenses Against Jailbreaking of LLMs via Role Specification", ""),
            ("Defense", "Text"),
        )

    def test_jailbreak_defense_titles_are_defenses(self):
        self.assertEqual(
            classify("Safety Anchor-Guided Adaptive Bias Decay for Jailbreak Defense", ""),
            ("Defense", "Text"),
        )

    def test_audio_titles_are_hybrid_not_vision(self):
        self.assertEqual(
            classify("Audio-Text Jailbreak Attack on Large Audio-Language Models", ""),
            ("Attack", "Hybrid"),
        )


if __name__ == "__main__":
    unittest.main()
