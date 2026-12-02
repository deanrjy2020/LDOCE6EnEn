"""Regression coverage for content issues found on December 1."""
import re
import unittest

from tests.test_bare_headword_crossrefs import ANCHOR_PREFIX
from tests.test_dictionary_content import bodies


class ReviewContentTests(unittest.TestCase):
    def test_cryptography_is_highlighted_in_both_corpus_examples(self):
        for key in ('cryptographer', 'cryptography'):
            with self.subTest(key=key):
                examples = [
                    line for body in bodies(key) for line in body.splitlines()
                    if '<li>' in line and 'involves the use of a shared key' in line
                ]
                self.assertEqual(len(examples), 1)
                self.assertIn('Secret-key <span class="nodeword">cryptography</span>', examples[0])

    def test_crossreferences_land_on_the_intended_senses(self):
        cases = (
            ('rip-off', 'a rip-off of a hit movie', 'rip', 'rip_1_s15', 3,
             'take words, ideas etc from someone else'),
            ('trail', 'hit the trail/road', 'hit', 'hit_1_s13', 13, 'to begin a journey'),
            ('eye', "here's mud in your eye", 'mud', 'mud_s2', 2,
             'used for expressing good wishes'),
            ('cross', 'if an entertainer crosses over', 'crossover', 'crossover_s1', 1,
             'the change a popular performer makes'),
            ('pitch', 'if a ship or an aircraft pitches', 'roll', 'roll_2_s10', 9,
             'the movement of a ship or plane'),
            ('run-off', 'play-off', 'run', 'run_1_s2', 2, 'to run in a race'),
        )
        for source, cue, target, anchor, sense, definition in cases:
            with self.subTest(source=source):
                href = f'entry://{target}#{ANCHOR_PREFIX}{anchor}'
                lines = [line for body in bodies(source) for line in body.splitlines() if cue in line]
                self.assertTrue(any(re.search(
                    rf'href="{href}"[^\n]*?<span class="refsensenum">\({sense}\)</span></a>',
                    line,
                ) for line in lines), href)
                start = f'<a name="{ANCHOR_PREFIX}{anchor}"></a>'
                sections = [body.split(start, 1)[1] for body in bodies(target) if start in body]
                self.assertEqual(len(sections), 1)
                definition_at = sections[0].index('<span class="def">')
                self.assertIn(definition, sections[0][definition_at:].split('</span>', 1)[0])
