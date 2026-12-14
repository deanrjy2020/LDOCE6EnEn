import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

import generate_prep_collocations as gpc


class PrepCollocationsOutputTests(unittest.TestCase):
    def setUp(self):
        self.cards_path = ROOT / 'dictionary/entries-jumps/prep_collocations.txt'
        self.links_path = ROOT / 'dictionary/entries-links/prep_collocation_links.txt'
        self.existing = gpc.load_existing_keys(ROOT / 'dictionary')

    def _parse_cards(self):
        self.assertTrue(self.cards_path.is_file(), 'prep_collocations.txt must exist')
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
        self.assertTrue(self.links_path.is_file(), 'prep_collocation_links.txt must exist')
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

    def test_card_and_link_counts(self):
        cards = self._parse_cards()
        links = self._parse_links()
        self.assertGreaterEqual(len(cards), 6200, 'Too few prep collocation jump cards generated')
        self.assertLessEqual(len(cards), 6800, 'Unexpectedly many prep collocation jump cards generated')
        # Shared queries can move from redirects to cards in lookup_collisions.txt.
        self.assertGreaterEqual(len(links), 1850, 'Too few prep collocation link redirects generated')
        self.assertLessEqual(len(links), 2400, 'Unexpectedly many prep collocation link redirects generated')

    def test_sorted_casefold_order(self):
        cards_keys = list(self._parse_cards().keys())
        links_keys = list(self._parse_links().keys())
        self.assertEqual(cards_keys, sorted(cards_keys, key=str.casefold))
        self.assertEqual(links_keys, sorted(links_keys, key=str.casefold))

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
            )
        }
        for key in cards:
            self.assertNotIn(key.casefold(), forbidden_cards_cf, f'Card key conflicts with @@@LINK: {key}')
            self.assertGreaterEqual(len(key.split()), 2, f'Single-word key found: {key}')
        for src, target in links.items():
            self.assertNotIn(src.casefold(), forbidden_links_cf, f'Link key conflicts with existing corpus: {src}')
            self.assertNotIn(src.casefold(), cards_cf, f'Link key conflicts with card key: {src}')
            self.assertIn(target, cards, f'Link target missing from prep_collocations.txt: {src} -> {target}')
            self.assertNotIn(target, links, f'Circular/chained link target: {src} -> {target}')

    def test_html_structure_of_jump_cards(self):
        css_text = (ROOT / 'dictionary/resources/LDOCE6EnEn.css').read_text(encoding='utf-8')
        self.assertRegex(
            css_text,
            r'\.phrvbref\s+\.propformprep[^{]*\{[^}]*display:\s*inline',
            'LDOCE6EnEn.css must override .propformprep to display:inline inside .phrvbref',
        )
        cards = self._parse_cards()
        for key, body in list(cards.items())[:100]:
            self.assertIn('<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css">', body)
            self.assertIn('<div class="entry"><div class="phrvbref">', body)
            self.assertIn('<div class="refline">', body)
            self.assertNotIn('style=', body)
            self.assertIn('<span class="crossref">', body)
            self.assertIn('href="entry://', body)
            self.assertIn('<span class="propformprep">', body)
            self.assertIn('<span class="refhwd">', body)

    def test_representative_prep_collocations_present(self):
        cards = self._parse_cards()
        links = self._parse_links()
        self.assertIn('nip at', cards)
        self.assertEqual(cards['nip at'].count('class="refline"'), 2)
        self.assertIn('<span class="refhwd">nip</span>', cards['nip at'])
        self.assertIn('to bite someone or something lightly', cards['nip at'])
        self.assertIn('if cold weather or the wind nips at part of your body or at a plant', cards['nip at'])
        self.assertIn('abbreviation of/for', cards)
        self.assertEqual(links.get('abbreviation of'), 'abbreviation of/for')
        self.assertEqual(links.get('abbreviation for'), 'abbreviation of/for')


if __name__ == '__main__':
    unittest.main()
