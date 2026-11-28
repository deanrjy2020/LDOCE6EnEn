"""Bullet-only example spans are empty UI slots."""
from pathlib import Path
import unittest

ENTRIES = Path(__file__).resolve().parents[1] / 'dictionary' / 'entries'
EMPTY_EXAMPLE = '<span class="example"><span class="neutral">· </span></span>'


class EmptyExampleSlotTests(unittest.TestCase):
    def assert_no_empty_slots(self, first, last):
        affected = []
        for index in range(first, last + 1):
            path = ENTRIES / f'part-{index:03d}.txt'
            if EMPTY_EXAMPLE in path.read_text(encoding='utf-8'):
                affected.append(path.name)
        self.assertEqual(affected, [])

    def test_empty_slots_batch_1(self):
        self.assert_no_empty_slots(1, 190)

    def test_empty_slots_batch_2(self):
        self.assert_no_empty_slots(191, 380)

    def test_empty_slots_batch_3(self):
        self.assert_no_empty_slots(381, 565)
