"""Regression tests: captions must not silently change scientific claims."""
import json
import unittest
from pathlib import Path

from theory_studio.captions import export, parse_words, scientific_transcript_tokens


ROOT = Path(__file__).resolve().parents[1]


class ScientificCaptionTests(unittest.TestCase):
    def test_meaningful_differences_remain_distinct(self):
        for approved, altered in (
            ("Value is −1.5.", "Value is 1.5."),
            ("Value is 1.5.", "Value is 15."),
            ("Value is 1,000.", "Value is 1000."),
            ("The result is x+y.", "The result is x−y."),
            ("The result is x².", "The result is x2."),
            ("The result is x^2.", "The result is x2."),
            ("The expression is 2!", "The expression is 2"),
            ("The expression is x!", "The expression is x"),
            ("The relation is x≤y.", "The relation is x<y."),
            ("Expressed in m.", "Expressed in M."),
            ("The frequency is MHz.", "The frequency is mHz."),
            ("It is a part.", "It is apart."),
            ("The value is minus one point five.", "The value is one point five."),
        ):
            with self.subTest(approved=approved, altered=altered):
                self.assertNotEqual(scientific_transcript_tokens(approved),
                                    scientific_transcript_tokens(altered))

    def test_benign_typography_and_prose_punctuation(self):
        for approved, equivalent in (
            ("Watch the slope.", "watch   the slope"),
            ("Value is −1.5.", "Value is -1.5."),
            ("Don't divide by zero.", "Don’t divide by zero"),
            ("The second point approaches the first. The secant slope is two x plus h.",
             "the second point approaches the first the secant slope is two x plus h."),
        ):
            with self.subTest(approved=approved, equivalent=equivalent):
                self.assertEqual(scientific_transcript_tokens(approved),
                                 scientific_transcript_tokens(equivalent))

    def test_export_rejects_changed_sign_or_magnitude(self):
        for approved, altered in (("Value is −1.5.", "Value is 1.5."),
                                  ("Value is 1.5.", "Value is 15.")):
            with self.subTest(approved=approved, altered=altered):
                plan = json.loads((ROOT / "examples/production/script.json").read_text())
                plan["beats"][0]["narration"] = approved
                rows = []
                for i, beat in enumerate(plan["beats"]):
                    tokens = (altered if i == 0 else beat["narration"]).split()
                    slot = (beat["end"] - beat["start"]) / len(tokens)
                    for j, token in enumerate(tokens):
                        start = beat["start"] + (j + 0.1) * slot
                        rows.append({"text": token, "start": start, "end": start + 0.5 * slot})
                with self.assertRaisesRegex(ValueError, "differs from approved script"):
                    export(plan, parse_words(rows, plan["duration"]))
