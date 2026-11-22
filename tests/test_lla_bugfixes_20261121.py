"""Tests for LLA bugfixes: backticks, hyphen spacing, parenthesis spacing, and its release."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"
ENTRIES_DIR = ROOT / "dictionary" / "entries"

PRE_FIX_TARGETS = [
    "`a product and a tool of the old totalitarian regime'",
    "She's `Mrs' now",
    "`I hear you took a bit of a beating last night.' 'Yeah, we lost 12 -2.'",
    "2- 0 defeat",
    "the man ( fiancé ) or woman ( fiancée ) that you are going to get married to",
    "since it's release last August",
    "pick- up and a big truck",
    "brightly- coloured",
    "dimly- lit",
    "smashed- up",
    "self- defeating",
    "fair- minded",
    "anti- nuclear",
    "rock- hard",
    "well- informed",
    "second- in-command",
    "old- fashioned",
    "first- hand",
    "drought- stricken",
    "sixteen-year- old",
    "full- flavoured",
]

POST_FIX_EXPECTED = [
    "'a product and a tool of the old totalitarian regime'",
    "She's 'Mrs' now",
    "'I hear you took a bit of a beating last night.' 'Yeah, we lost 12-2.'",
    "2-0 defeat",
    "the man (fiancé) or woman (fiancée) that you are going to get married to",
    "since its release last August",
    "pick-up and a big truck",
    "brightly-coloured",
    "dimly-lit",
    "smashed-up",
    "self-defeating",
    "fair-minded",
    "anti-nuclear",
    "rock-hard",
    "well-informed",
    "second-in-command",
    "old-fashioned",
    "first-hand",
    "drought-stricken",
    "sixteen-year-old",
    "full-flavoured",
]


class LlaBugfixes20261121Tests(unittest.TestCase):
    def test_lla_export_no_pre_fix_anomalies(self):
        with open(LLA_PATH, "r", encoding="utf-8") as f:
            text = f.read()
        for target in PRE_FIX_TARGETS:
            self.assertNotIn(target, text, f"Pre-fix target still in LLA export: {target}")

    def test_lla_export_has_post_fix_expected(self):
        with open(LLA_PATH, "r", encoding="utf-8") as f:
            text = f.read()
        for exp in POST_FIX_EXPECTED:
            self.assertIn(exp, text, f"Expected post-fix string missing from LLA export: {exp}")

    def test_entries_no_pre_fix_anomalies(self):
        found = []
        for p in sorted(ENTRIES_DIR.glob("part-*.txt")):
            with open(p, "r", encoding="utf-8") as f:
                c = f.read()
            for target in PRE_FIX_TARGETS:
                if target in c:
                    found.append((p.name, target))
        self.assertEqual(found, [], f"Pre-fix targets still present in entries: {found[:5]}")


if __name__ == "__main__":
    unittest.main()
