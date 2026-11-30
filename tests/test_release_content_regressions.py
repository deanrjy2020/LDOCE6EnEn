"""Regression coverage for punctuation changed in the 2026.11.21 release."""
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for


class ReleaseContentRegressions(unittest.TestCase):
    def setUp(self):
        self.source = source_for(ROOT / 'dictionary')

    def test_truncated_examples_keep_ellipses(self):
        cases = (
            ('anthem', 'And the national anthem will be played by'),
            ('national', 'And the national anthem will be played by'),
            ('air conditioner', 'An air conditioner or at least a fan'),
            ('add', 'Twenty hours, $ 14m and 33 actors-it all adds up to'),
        )
        for key, example in cases:
            with self.subTest(key=key):
                visible = re.sub(r'<[^>]+>', '', ''.join(self.source.bodies(key)))
                self.assertIn(example + '...', visible)
                self.assertNotRegex(visible, re.escape(example) + r'\.(?!\.)')

    def test_comma_definition_displays_the_literal_sign(self):
        for key in ('comma', 'apostrophe'):
            with self.subTest(key=key):
                body = ''.join(self.source.bodies(key))
                self.assertIn('the sign , that is used to separate things in a list', body)
                self.assertNotIn('the sign, that is used to separate things in a list', body)
                self.assertIn('the sign ; that is used to separate words in a list', body)
