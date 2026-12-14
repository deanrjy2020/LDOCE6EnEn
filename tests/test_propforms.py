import re
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

import generate_propforms as gp
from lookup_keys import auxiliary_records


class PropformsOutputTests(unittest.TestCase):
    def setUp(self):
        self.cards_path = ROOT / 'dictionary/entries-jumps/propforms.txt'
        self.links_path = ROOT / 'dictionary/entries-links/propform_links.txt'
        self.existing = gp.load_existing_keys(ROOT / 'dictionary')

    def _parse_cards(self):
        self.assertTrue(self.cards_path.is_file(), 'propforms.txt must exist')
        cards = {}
        for rec in self.cards_path.read_text(encoding='utf-8').split('</>\n'):
            if not rec.strip():
                continue
            key, body = rec.split('\n', 1)
            key = key.strip()
            self.assertNotIn(key, cards, f'Duplicate card key: {key}')
            cards[key] = body.strip()
        return cards

    def _parse_links(self):
        self.assertTrue(self.links_path.is_file(), 'propform_links.txt must exist')
        links = {}
        for rec in self.links_path.read_text(encoding='utf-8').split('</>\n'):
            if not rec.strip():
                continue
            key, body = rec.split('\n', 1)
            key = key.strip()
            body = body.strip()
            self.assertNotIn(key, links, f'Duplicate link key: {key}')
            self.assertTrue(body.startswith('@@@LINK='), f'Link record must start with @@@LINK=: {key}')
            links[key] = body[len('@@@LINK='):].strip()
        return links

    def test_independent_short_forms_still_open_their_jump_cards(self):
        # These are complete query forms, not a prefix of the canonical card key.
        cards, links = self._parse_cards(), self._parse_links()
        for alias, target in {
            'it is rare to do': 'it is rare for to do',
            'transmit to': 'transmit from to',
        }.items():
            with self.subTest(alias=alias):
                self.assertEqual(links.get(alias), target)
                self.assertIn(target, cards)

    def test_card_and_link_counts(self):
        cards = self._parse_cards()
        links = self._parse_links()
        self.assertGreaterEqual(len(cards), 5000, 'Too few propform jump cards generated')
        self.assertLessEqual(len(cards), 5700, 'Unexpectedly many propform jump cards generated')
        self.assertGreaterEqual(len(links), 2100, 'Too few propform link redirects generated')
        self.assertLessEqual(len(links), 2800, 'Unexpectedly many propform link redirects generated')

    def test_sorted_casefold_order(self):
        cards_keys = list(self._parse_cards().keys())
        links_keys = list(self._parse_links().keys())
        self.assertEqual(cards_keys, sorted(cards_keys, key=str.casefold))
        self.assertEqual(links_keys, sorted(links_keys, key=str.casefold))

    def test_no_single_word_or_placeholder_short_keys(self):
        ph_re = re.compile(
            r"\b(?:somebody(?:'s)?|something(?:'s)?|someone(?:'s)?"
            r"|yourself|oneself|sb(?:'s)?|sth(?:'s)?)\b",
            re.IGNORECASE,
        )
        cards = self._parse_cards()
        for k in cards:
            self.assertGreaterEqual(len(k.split()), 2, f'Single-word key found: {k}')
            self.assertFalse(ph_re.search(k) and len(k.split()) <= 3, f'Placeholder short key found: {k}')
            self.assertIsNone(re.match(r'^[\'"\u2026.,;!? +]', k), f'Leading punct key found: {k}')

    def test_no_conflicts_and_valid_redirect_targets(self):
        cards = self._parse_cards()
        links = self._parse_links()
        cards_cf = {k.casefold() for k in cards}
        forbidden_cards_cf = {
            k.casefold()
            for k in (
                self.existing['var_links']
                | self.existing['pv_links']
                | self.existing['lu_links']
                | self.existing['collo_links']
                | self.existing['prep_links']
            )
        }
        forbidden_links_cf = {
            k.casefold()
            for k in (
                self.existing['manifest']
                | self.existing['var_links']
                | self.existing['pv_cards']
                | self.existing['pv_links']
                | self.existing['lu_cards']
                | self.existing['lu_links']
                | self.existing['collo_cards']
                | self.existing['collo_links']
                | self.existing['prep_cards']
                | self.existing['prep_links']
            )
        }
        for key in cards:
            self.assertNotIn(key.casefold(), forbidden_cards_cf, f'Card key conflicts with @@@LINK: {key}')
        allowed_targets = {
            key.casefold()
            for path in self.cards_path.parent.glob('*.txt')
            for key, _ in auxiliary_records(path)
        }
        for src, target in links.items():
            self.assertNotIn(src.casefold(), forbidden_links_cf, f'Link key conflicts with existing corpus: {src}')
            self.assertNotIn(src.casefold(), cards_cf, f'Link key conflicts with card key: {src}')
            self.assertTrue(target.casefold() in allowed_targets,
                            f'Link target missing from jump cards: {src} -> {target}')
            self.assertNotIn(target, links, f'Circular/chained link target: {src} -> {target}')

    def test_html_structure_of_jump_cards(self):
        css_text = (ROOT / 'dictionary/resources/LDOCE6EnEn.css').read_text(encoding='utf-8')
        self.assertRegex(
            css_text,
            r'\.phrvbref\s+\.propform\b[^{]*\{[^}]*display:\s*inline',
            'LDOCE6EnEn.css must override .propform to display:inline inside .phrvbref',
        )
        cards = self._parse_cards()
        for key, body in list(cards.items())[:100]:
            self.assertIn('<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css">', body)
            self.assertIn('<div class="entry"><div class="phrvbref">', body)
            self.assertIn('<div class="refline">', body)
            self.assertNotIn('style=', body)
            self.assertIn('<span class="crossref">', body)
            self.assertIn('href="entry://', body)
            self.assertIn('<span class="propform">', body)
            self.assertIn('<span class="refhwd">', body)

    def test_representative_propforms_present(self):
        cards = self._parse_cards()
        links = self._parse_links()
        self.assertIn('be abbreviated to', cards)
        self.assertIn('ability to do', cards)
        self.assertIn('<span class="def">', cards['ability to do'])
        self.assertIn('be in accord with', cards)
        self.assertIn('accuse of doing', cards)
        self.assertIn('<span class="def">', cards['accuse of doing'])
        self.assertEqual(links.get('accuse of'), 'accuse of doing')


if __name__ == '__main__':
    unittest.main()
