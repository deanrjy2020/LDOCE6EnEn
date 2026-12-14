import re
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

import generate_collocations as gc
import generate_lexical_units as glu
from lookup_keys import auxiliary_records


class CollocationsGeneratorTests(unittest.TestCase):
    def test_split_collo_inner_with_nested_label_and_stray_paren(self):
        raw, labels = gc._split_collo_inner(
            'an age-old tradition/practice/custom etc<span class="geo"> British English</span>'
        )
        self.assertEqual(raw, 'an age-old tradition/practice/custom etc')
        self.assertEqual(labels, '<span class="geo"> British English</span>')

        raw2, labels2 = gc._split_collo_inner(' on high alert<span class="neutral">)</span>')
        self.assertEqual(raw2, 'on high alert')
        self.assertEqual(labels2, '')

    def test_existing_redirect_does_not_change_card_ownership(self):
        entries = {
            'As if': [
                {
                    'host': 'as',
                    'anchor': '6504937708254a64972bf4d4ccdfcc9d_as_2_s12',
                    'canonical': 'As if',
                    'seed_with_parens': 'As if',
                    'raw_text': 'As if!',
                    'labels_html': '<span class="registerlab"> spoken</span>',
                    'gloss_html': '',
                },
            ],
        }
        existing = {
            'manifest': set(),
            'pv_cards': set(),
            'pv_links': set(),
            'pv_links_map': {},
            'lu_cards': {'as if/as though'},
            'lu_links': {'as if'},
            'lu_links_map': {'as if': 'as if/as though'},
            'var_links': set(),
        }
        cards, links, _ = gc.build_cards_and_links(entries, existing)
        self.assertNotIn('As if', links)
        self.assertNotIn('as if/as though', cards)
        self.assertIn('<span class="refhwd">as</span>', cards['As if'])

    def test_skip_rules_applied_at_scan(self):
        # Simulate what scan would produce for problematic raw texts,
        # and verify the skip rules prevent them from reaching entries_by_key.
        import generate_collocations as _gc

        # These should produce canonical < 2 words OR be caught by leading-punct rule, and be skipped
        for raw in ('... say ...', 'heterosexual', 'triangle'):
            canonical = glu.to_canonical_key(raw)
            self.assertLess(
                len(canonical.split()), 2,
                f'{raw!r} should produce a single-word canonical, got {canonical!r}',
            )
        # 'etc. etc.' -> '. .' (2 tokens) but caught by leading-punct rule
        canonical_etc = glu.to_canonical_key('etc. etc.')
        self.assertTrue(
            re.match(r'^[\'"\u2026.,;!? ]', canonical_etc),
            f"'etc. etc.' -> {canonical_etc!r} should be caught by leading-punct rule",
        )

        # These should produce placeholder-only short keys and be skipped
        _PH_RE = re.compile(
            r'\b(?:somebody(?:\'s)?|something(?:\'s)?|someone(?:\'s)?'
            r'|yourself|oneself|sb(?:\'s)?|sth(?:\'s)?)\b', re.IGNORECASE
        )
        for raw in ('discharge yourself', 'disengage yourself', 'worry yourself',
                    'allot somebody something', "somebody's forefathers"):
            canonical = glu.to_canonical_key(raw)
            self.assertTrue(
                _PH_RE.search(canonical) and len(canonical.split()) <= 3,
                f'{raw!r} -> {canonical!r} should be caught by placeholder+short rule',
            )

        # Leading-punctuation key should be skipped
        raw_punc = "' \u2026,' somebody advised"
        canonical_punc = glu.to_canonical_key(raw_punc)
        self.assertTrue(
            re.match(r'^[\'"\u2026.,;!? ]', canonical_punc),
            f'{raw_punc!r} -> {canonical_punc!r} should be caught by leading-punct rule',
        )

    def test_extract_enclosing_def_priority_and_box_boundary(self):
        # 1. Subsense def takes priority over parent sense def
        html_sub = (
            '<span class="sense"><span class="def"> parent def</span>'
            '<span class="subsense"><span class="def"> child def</span>'
            '<span class="gramexa"><span class="propformprep">nip at</span></span></span></span>'
        )
        pos_sub = html_sub.find('<span class="propformprep">')
        self.assertEqual(gc._extract_enclosing_def(html_sub, pos_sub), '<span class="def"> child def</span>')

        # 2. Sense-level gramexa after a subsense must pick parent sense def, not sibling subsense def
        html_sib = (
            '<span class="sense"><span class="def"> parent def</span>'
            '<span class="subsense"><span class="def"> child def</span></span>'
            '<span class="gramexa"><span class="propformprep">nip at</span></span></span>'
        )
        pos_sib = html_sib.find('<span class="propformprep">')
        self.assertEqual(gc._extract_enclosing_def(html_sib, pos_sib), '<span class="def"> parent def</span>')

        # 3. Stop at collobox/thesbox boundary so box items do not inherit an unrelated sense def
        html_box = (
            '<span class="sense"><span class="def"> parent def</span>'
            '<span class="collobox"><span class="collo">foo bar</span></span></span>'
        )
        pos_box = html_box.find('<span class="collo">')
        self.assertEqual(gc._extract_enclosing_def(html_box, pos_box), '')


class CollocationsOutputTests(unittest.TestCase):
    def setUp(self):
        self.cards_path = ROOT / 'dictionary/entries-jumps/collocations.txt'
        self.links_path = ROOT / 'dictionary/entries-links/collocation_links.txt'
        self.existing = gc.load_existing_keys(ROOT / 'dictionary')


    def _all_jump_keys(self):
        if getattr(self, '_jump_keys_cache', None) is None:
            keys = set()
            for path in (ROOT / 'dictionary/entries-jumps').glob('*.txt'):
                for rec in path.read_text(encoding='utf-8').split('</>\n'):
                    if rec.strip():
                        keys.add(rec.split('\n', 1)[0].strip())
            self._jump_keys_cache = keys
        return self._jump_keys_cache

    def _manifest_cf(self):
        if getattr(self, '_manifest_cf_cache', None) is None:
            self._manifest_cf_cache = {k.casefold()
                                       for k in self.existing['manifest']}
        return self._manifest_cf_cache

    def _parse_cards(self):
        self.assertTrue(self.cards_path.is_file(), 'collocations.txt must exist')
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
        self.assertTrue(self.links_path.is_file(), 'collocation_links.txt must exist')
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
        self.assertGreaterEqual(len(cards), 6400, 'Too few collocation jump cards generated')
        self.assertLessEqual(len(cards), 7000, 'Unexpectedly many collocation jump cards generated')
        self.assertGreaterEqual(len(links), 13500, 'Too few collocation link redirects generated')
        self.assertLessEqual(len(links), 15000, 'Unexpectedly many collocation link redirects generated')

    def test_sorted_casefold_order(self):
        cards_keys = list(self._parse_cards().keys())
        links_keys = list(self._parse_links().keys())
        self.assertEqual(cards_keys, sorted(cards_keys, key=str.casefold))
        self.assertEqual(links_keys, sorted(links_keys, key=str.casefold))

    def test_no_single_word_bare_keys(self):
        cards = self._parse_cards()
        bare = [k for k in cards if len(k.split()) == 1 and '-' not in k and '/' not in k]
        self.assertEqual(bare, [], f'Bare single-word keys found: {bare}')

    def test_no_placeholder_only_short_keys(self):
        ph_re = re.compile(
            r'\b(?:somebody(?:\'s)?|something(?:\'s)?|someone(?:\'s)?'
            r'|yourself|oneself|sb(?:\'s)?|sth(?:\'s)?)\b', re.IGNORECASE
        )
        cards = self._parse_cards()
        bad = [k for k in cards if ph_re.search(k) and len(k.split()) <= 3]
        self.assertEqual(bad, [], f'Placeholder-only short keys found: {bad}')

    def test_no_leading_punctuation_keys(self):
        cards = self._parse_cards()
        bad = [k for k in cards if re.match(r'^[\'"\u2026.,;!? ]', k)]
        self.assertEqual(bad, [], f'Keys with leading punctuation found: {bad}')

    def test_no_conflicts_and_valid_redirect_targets(self):
        cards = self._parse_cards()
        links = self._parse_links()
        cards_cf = {k.casefold() for k in cards}
        forbidden_cards_cf = {
            k.casefold()
            for k in (self.existing['var_links'] | self.existing['pv_links'] | self.existing['lu_links'])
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
            )
        }
        for key in cards:
            self.assertNotIn(key.casefold(), forbidden_cards_cf, f'Card key conflicts with @@@LINK: {key}')
            self.assertNotIn('\u2194', key, f'Arrow found in card key: {key}')
            self.assertNotIn('(', key, f'Parenthesis found in card key: {key}')
            self.assertNotIn(')', key, f'Parenthesis found in card key: {key}')
        for src, target in links.items():
            self.assertNotIn(src.casefold(), forbidden_links_cf, f'Link key conflicts with existing corpus: {src}')
            self.assertNotIn(src.casefold(), cards_cf, f'Link key conflicts with card key: {src}')
            # Targets may live in another jumps file or the manifest
            # (e.g. people say that -> is said to be/do, the one collocation
            # alias whose target lives outside collocations.txt);
            # validate_redirects is
            # the global check.
            self.assertTrue(
                target in cards or target in self._all_jump_keys()
                or target.casefold() in self._manifest_cf(),
                f'Link target missing everywhere: {src} -> {target}')
            self.assertNotIn(target, links, f'Circular/chained link target: {src} -> {target}')
            self.assertEqual(src.count('('), src.count(')'), f'Unbalanced parens in link key: {src}')

    def test_html_structure_of_jump_cards(self):
        cards = self._parse_cards()
        for key, body in list(cards.items())[:100]:
            self.assertIn('<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css">', body)
            self.assertIn('<div class="entry"><div class="phrvbref">', body)
            self.assertIn('<div class="refline">', body)
            self.assertNotIn('style=', body)
            self.assertIn('<span class="crossref">', body)
            self.assertIn('href="entry://', body)
            self.assertIn('<span class="collo">', body)
            self.assertIn('<span class="refhwd">', body)
            for line in body.splitlines():
                if 'class="gloss"' in line and '</a>' in line:
                    self.assertLess(line.index('</a>'), line.index('class="gloss"'))

    def test_representative_collocations_present(self):
        cards = self._parse_cards()
        links = self._parse_links()
        self.assertIn('fall into abeyance', cards)
        self.assertIn('abeyance', cards['fall into abeyance'])
        self.assertIn('no longer be used', cards['fall into abeyance'])
        self.assertIn('above freezing/zero', cards)
        self.assertNotIn('above freezing', links)  # already in lexical_unit_links.txt
        self.assertIsNone(links.get('above zero'))
        shared_cards = dict(auxiliary_records(self.cards_path.with_name('lookup_collisions.txt')))
        above_zero = shared_cards.get('above zero', '')
        self.assertIn('above_1_s2"', above_zero)
        self.assertIn('zero_1_s3"', above_zero)
        self.assertIn('get/go from A to B', cards)
        self.assertEqual(links.get('get from A to B'), 'get/go from A to B')
        self.assertEqual(links.get('go from A to B'), 'get/go from A to B')

    def test_problem_keys_absent(self):
        cards = self._parse_cards()
        for bad in [
            '. .', 'say', 'heterosexual', 'homographs', 'homosexual',
            'telesales', 'triangle', 'trilingual', 'waterproofs',
            "' \u2026,' somebody advised", 'allot somebody something',
            'discharge yourself', 'disengage yourself',
            'forgive somebody something', "somebody's forefathers",
            'worry yourself',
        ]:
            self.assertNotIn(bad, cards, f'Problem key still present: {bad!r}')


if __name__ == '__main__':
    unittest.main()
