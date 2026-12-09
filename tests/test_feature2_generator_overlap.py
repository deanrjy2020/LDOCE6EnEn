import importlib
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

from lookup_keys import auxiliary_records
from phrasal_coverage import PhrasalCoverage, drop_newly_covered_rows


PROJECT = ROOT / 'dictionary'
PREFIX = '6504937708254a64972bf4d4ccdfcc9d_'


class Feature2CoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.coverage = PhrasalCoverage(PROJECT)

    def test_tracks_only_same_query_host_and_block(self):
        covers = self.coverage.covers
        self.assertTrue(covers('COVER UP', 'cover', PREFIX + 'cover_1_s31'))
        self.assertTrue(covers('cover up', 'cover', PREFIX + 'cover_1_s25'))
        self.assertFalse(covers('cover yourself up', 'cover', PREFIX + 'cover_1_s31'))
        self.assertFalse(covers('cover-up', 'cover', PREFIX + 'cover_1_s31'))
        self.assertFalse(covers('cover up', 'covered', PREFIX + 'cover_1_s31'))
        self.assertFalse(covers('cover up', 'cover', PREFIX + 'cover_1_s1'))

    def test_generators_render_only_uncovered_rows_and_preserve_alias_inputs(self):
        for module_name in ('generate_lexical_units', 'generate_collocations',
                            'generate_prep_collocations', 'generate_propforms'):
            with self.subTest(module=module_name):
                generator = importlib.import_module(module_name)
                existing = generator.load_existing_keys(PROJECT)
                def make(anchor, host='cover'):
                    return dict(host=host, anchor=PREFIX + anchor, raw_text='cover yourself up',
                                seed_with_parens='cover (yourself) up', labels_html='',
                                gloss_html='', def_html='')
                rows = {'cover up': [make('cover_1_s31'), make('cover_1_s1')],
                        'cover yourself up': [make('cover_1_s31')]}
                expected_aliases = generator.build_cards_and_links(
                    rows, {**existing, 'phrasal_coverage': None})[1]
                cards, aliases, _ = generator.build_cards_and_links(rows, existing)
                self.assertNotIn(PREFIX + 'cover_1_s31', cards['cover up'])
                self.assertIn(PREFIX + 'cover_1_s1', cards['cover up'])
                self.assertIn(PREFIX + 'cover_1_s31', cards['cover yourself up'])
                self.assertEqual(aliases, expected_aliases)

    def test_alias_repair_filters_new_duplicates_without_rewriting_legacy_cards(self):
        def row(anchor):
            return f'<div class="refline"><a href="entry://cover#{PREFIX + anchor}">link</a></div>\n'
        covered = row('cover_1_s31')
        other = row('cover_1_s1')
        jumps = {'lookup_collisions.txt': {'cover up': covered + other, 'another key': covered},
                 'propforms.txt': {'cover up': covered}}
        before = {'lookup_collisions.txt': {'cover up': other}, 'propforms.txt': {'cover up': covered}}
        drop_newly_covered_rows(jumps, before, self.coverage)
        self.assertEqual(jumps['lookup_collisions.txt'], {'cover up': other, 'another key': covered})
        self.assertEqual(jumps['propforms.txt'], {'cover up': covered})

    def test_saved_jump_cards_drop_duplicates_but_keep_unrelated_references(self):
        p = PROJECT / 'entries-jumps'
        pv = {key.casefold(): body for key, body in auxiliary_records(p / 'phrasal_verbs.txt')}
        for filename, query, head, excluded in (
            ('lexical_units.txt', 'wait up', 'wait_1_s48', ('wait_1_s50',)),
            ('collocations.txt', 'clear out', 'clear_2_s31', ('clear_2_s33',)),
            ('propforms.txt', 'back up', 'back_3_s23', ('back_3_s27', 'back_3_s28')),
            ('propforms.txt', 'cover up', 'cover_1_s25', ('cover_1_s31',)),
        ):
            with self.subTest(query=query):
                cards = {key.casefold(): body for key, body in auxiliary_records(p / filename)}
                self.assertIn(PREFIX + head, pv[query])
                for target in excluded:
                    self.assertNotIn(PREFIX + target, cards.get(query, ''))
        propforms = dict(auxiliary_records(p / 'propforms.txt'))
        for query, survivor in {'cut off': 'cut_1_s1', 'get off': 'get_s1',
                                'pull over': 'pull_1_s1', 'return to': 'return_1_s2'}.items():
            self.assertIn(PREFIX + survivor, propforms[query])


if __name__ == '__main__':
    unittest.main()
