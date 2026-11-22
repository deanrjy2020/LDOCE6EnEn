"""Preserve embedded glosses while attaching terminal punctuation correctly."""
from pathlib import Path
import html
import re
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for

SOURCE_CASES = [('bit', '· Can you turn that off a minute (=for a minute)?in a minute/moment: '),
 ('brief', '· Can you turn that off a minute (=for a minute)?in a minute/moment: '),
 ('extreme',
  "· Whenever I'm at home, my husband seems to be out, and vice versa (=when I am out, he's at "
  'home)!'),
 ('little', '· Can you turn that off a minute (=for a minute)?in a minute/moment: '),
 ('long', '· Can you turn that off a minute (=for a minute)?in a minute/moment: '),
 ('opposite',
  "· Whenever I'm at home, my husband seems to be out, and vice versa (=when I am out, he's at "
  'home)!'),
 ('reverse',
  "· Whenever I'm at home, my husband seems to be out, and vice versa (=when I am out, he's at "
  'home)!'),
 ('second', '· Can you turn that off a minute (=for a minute)?in a minute/moment: '),
 ('time', '· Can you turn that off a minute (=for a minute)?in a minute/moment: '),
 ('vice versa',
  "· Whenever I'm at home, my husband seems to be out, and vice versa (=when I am out, he's at "
  'home)!'),
 ('way',
  "· Whenever I'm at home, my husband seems to be out, and vice versa (=when I am out, he's at "
  'home)!'),
 ('while', '· Can you turn that off a minute (=for a minute)?in a minute/moment: ')]

EXPORT_CASES = [('someone or something that is completely different from someone or something else',
  'EXAMPLE0',
  "Whenever I'm at home, my husband seems to be out, and vice versa (=when I am out, he's at home)!"),
 ('a short time', 'EXAMPLE2', 'Can you turn that off a minute (=for a minute)?')]

class LLAGlossPunctuationTests(unittest.TestCase):
    def test_reviewed_source_fields(self):
        source = source_for(ROOT / 'dictionary')
        for key, expected in SOURCE_CASES:
            with self.subTest(key=key, expected=expected):
                bodies = source.bodies(key)
                self.assertTrue(bodies)
                self.assertTrue(any(expected in html.unescape(re.sub('<[^>]*>', '', body))
                                    for body in bodies), expected)

    def test_reviewed_export_fields(self):
        lines = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf8').splitlines()
        fields = set()
        for line in lines:
            tokens = line.split('@@')
            fields.update((tokens[0], tag, value)
                          for tag, value in zip(tokens[1::2], tokens[2::2]))
        for expected in EXPORT_CASES:
            with self.subTest(expected=expected):
                self.assertTrue(expected in fields, expected)

    def test_no_space_before_closing_paren_in_exported_glosses(self):
        text = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf8')
        matches = re.findall(r'\(=[^)]+?\s+\)', text)
        self.assertEqual(matches, [], f"Found spurious spaces before closing paren in gloss: {matches[:5]}")
