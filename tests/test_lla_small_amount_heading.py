"""Keep the small-amount LLA section title consistent with its exports."""
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from content_test_source import source_for

DICTIONARY = ROOT / "dictionary"
TITLE = "a surprisingly small price/number/amount"


class SmallAmountHeadingTests(unittest.TestCase):
    def test_heading_in_entries(self):
        source = source_for(DICTIONARY)
        for key in ("all", "just", "mere", "more", "only"):
            with self.subTest(key=key):
                headings = [
                    heading
                    for body in source.bodies(key)
                    for heading in re.findall(r'<span class="secheading">([^<]+)</span>', body)
                    if heading.startswith(TITLE)
                ]
                self.assertEqual(headings, [TITLE])

    def test_heading_in_lla_exports(self):
        for name in ("extracted_lla.txt", "lla_plus_headings.txt"):
            with self.subTest(file=name):
                lines = (DICTIONARY / "lla" / name).read_text(encoding="utf-8").splitlines()
                headings = [line.split("@@", 1)[0] for line in lines if line.startswith(TITLE)]
                self.assertEqual(headings, [TITLE])
