"""Regression tests for period spacing fixes (batch 02: 'word .' -> 'word.')."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SHARD_DIR = ROOT / 'dictionary' / 'entries'
LLA_PATH = ROOT / 'dictionary' / 'lla' / 'extracted_lla.txt'

# Each entry: (old_substring, new_substring)
# These are the exact string pairs applied to source shard bodies.
SHARD_FIXES = [
    ('in fact .',              'in fact.'),
    ('back of his head .',     'back of his head.'),
    ('by telephone . Telephone', 'by telephone. Telephone'),
    ('other liquids . This',   'other liquids. This'),
    ('messy divorce .',        'messy divorce.'),
    ('world development .',    'world development.'),
    ('protective headgear .',  'protective headgear.'),
    ('perfectly possible .',   'perfectly possible.'),
    ('this scene was cut .',   'this scene was cut.'),
    ('"RoboCop" .',            '"RoboCop".'),
    ('conductor</span></span> . He', 'conductor</span></span>. He'),
]

LLA_FIXES = [
    ('in fact .',              'in fact.'),
    ('by telephone . Telephone', 'by telephone. Telephone'),
    ('"RoboCop" .',            '"RoboCop".'),
]


class PeriodSpacingBatchTwoTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Read all shards once; keep as list of (filename, text) for speed.
        cls.shards = [
            (p.name, p.read_text(encoding='utf-8'))
            for p in sorted(SHARD_DIR.glob('part-*.txt'))
        ]
        cls.lla_text = LLA_PATH.read_text(encoding='utf-8')

    def test_old_strings_absent_from_shards(self):
        """Old 'word .' substrings must not appear anywhere in shard bodies."""
        for old, _new in SHARD_FIXES:
            with self.subTest(old=old):
                hits = [name for name, text in self.shards if old in text]
                self.assertEqual(hits, [],
                    f"Old spaced phrase {old!r} still found in: {hits}")

    def test_new_strings_present_in_shards(self):
        """Fixed 'word.' substrings must appear in at least one shard."""
        for _old, new in SHARD_FIXES:
            with self.subTest(new=new):
                found = any(new in text for _name, text in self.shards)
                self.assertTrue(found,
                    f"Fixed phrase {new!r} not found in any shard")

    def test_old_strings_absent_from_lla(self):
        """Old 'word .' substrings must not appear in the LLA export."""
        for old, _new in LLA_FIXES:
            with self.subTest(old=old):
                self.assertNotIn(old, self.lla_text,
                    f"Old spaced phrase {old!r} still found in LLA export")

    def test_new_strings_present_in_lla(self):
        """Fixed 'word.' substrings must appear in the LLA export."""
        for _old, new in LLA_FIXES:
            with self.subTest(new=new):
                self.assertIn(new, self.lla_text,
                    f"Fixed phrase {new!r} not found in LLA export")


if __name__ == '__main__':
    unittest.main()
