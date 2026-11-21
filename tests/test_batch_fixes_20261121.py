"""Regression tests for LLA and corpus fixes (2026-11-21 batch)."""
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for


class BatchFixes20261121Tests(unittest.TestCase):
    def setUp(self):
        self.source = source_for(ROOT / 'dictionary')

    def test_possessive_doesnt_like(self):
        for key in ('possessive', 'possessively', 'possessiveness'):
            with self.subTest(key=key):
                text = ''.join(self.source.bodies(key))
                self.assertNotIn("doesn't ;like", text)
                self.assertIn("doesn't like", text)

    def test_strike_somebody_as_adjective(self):
        keys = ['cross', 'enter', 'idea', 'mind', 'occur', 'spring', 'strike', 'think', 'thought']
        for key in keys:
            with self.subTest(key=key):
                text = ''.join(self.source.bodies(key))
                self.assertNotIn('strike somebody as strike adjective', text)
                self.assertIn('strike somebody as adjective', text)

        lla_text = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf-8')
        self.assertNotIn('strike somebody as strike adjective', lla_text)
        self.assertIn('strike somebody as adjective', lla_text)

    def test_accident_single_period(self):
        for key in ('accidentally', 'inadvertence', 'inadvertent', 'inadvertently'):
            with self.subTest(key=key):
                text = ''.join(self.source.bodies(key))
                self.assertNotIn('accident..', text)
                self.assertIn('accident.', text)

    def test_date_parenthesis_spacing(self):
        date_punct_pat = re.compile(r'<span class="date">[^<]*?\s+</span>[,.;]')
        for path in (ROOT / 'dictionary/entries').glob('*.txt'):
            text = path.read_text(encoding='utf-8')
            matches = date_punct_pat.findall(text)
            self.assertEqual([], matches, f"Unexpected date spacing in {path.name}: {matches}")

        # Spot-check Dewey decimal system
        dewey_text = ''.join(self.source.bodies('Dewey decimal system'))
        self.assertIn('(1851–1931)</span>,', dewey_text)

    def test_childrens_play_area(self):
        text = ''.join(self.source.bodies('telephone'))
        self.assertNotIn('childrens play area', text)
        self.assertIn("children's play area", text)
