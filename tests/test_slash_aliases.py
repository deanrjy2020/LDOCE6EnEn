"""Slash alternatives must remain complete lookup phrases."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import generate_lexical_units as glu


class SlashAliasTests(unittest.TestCase):
    def aliases(self, phrase):
        return set(glu.generate_aliases(glu.to_canonical_key(phrase), phrase))

    def test_multiword_prepositions(self):
        self.assertEqual(self.aliases('bias against/towards/in favour of'),
                         {'bias against', 'bias towards', 'bias in favour of'})
        self.assertEqual(self.aliases('clue to/about/as to'),
                         {'clue to', 'clue about', 'clue as to'})

    def test_shared_verb_and_multiword_objects(self):
        self.assertEqual(self.aliases('answer the phone/a call/the door'),
                         {'answer the phone', 'answer a call', 'answer the door'})
        self.assertEqual(self.aliases('a big/smash/number 1 hit'),
                         {'a big hit', 'a smash hit', 'a number 1 hit'})

    def test_independent_groups(self):
        self.assertEqual(self.aliases('10/20 minutes before/after the hour'),
                         {'10 minutes before the hour', '10 minutes after the hour',
                          '20 minutes before the hour', '20 minutes after the hour'})

    def test_shared_units_and_optional_words(self):
        self.assertEqual(self.aliases('3 feet/1 cm/two inches thick'),
                         {'3 feet thick', '1 cm thick', 'two inches thick'})
        aliases = self.aliases('(far/rather/a little) too much')
        self.assertEqual(aliases, {'far too much', 'rather too much',
                                  'a little too much', 'too much'})

    def test_shared_suffix_and_paired_pronouns(self):
        from generate_phrasal_verbs import clean_hwd_to_keys
        self.assertEqual(set(clean_hwd_to_keys('cast about/around for')[2]),
                         {'cast about for', 'cast around for'})
        self.assertEqual(self.aliases('go up/come down in the world'),
                         {'go up in the world', 'come down in the world'})
        self.assertEqual(self.aliases('sure way to do/of doing'),
                         {'sure way to do', 'sure way of doing'})
        self.assertEqual(self.aliases('as fast as his/her legs could carry him/her'),
                         {'as fast as his legs could carry him',
                          'as fast as her legs could carry her'})

    def test_independent_reference_is_not_under_unrelated_idiom(self):
        from repair_slash_aliases import read_records
        cards = read_records(ROOT / 'dictionary/entries-jumps/prep_collocations.txt')
        self.assertTrue('away from' in cards, 'Missing independent away from card')
        self.assertIn('class="propformprep">away from', cards['away from'])
        for body in cards.values():
            if "a stone's throw" in body:
                self.assertNotIn('class="propformprep">away from', body)

    def test_existing_card_receives_new_alias_reference(self):
        from repair_slash_aliases import read_records
        cards = read_records(ROOT / 'dictionary/entries-jumps/collocations.txt')
        self.assertIn('call a doctor/the police/a cab', cards['call a cab'])
        phrase = 'look out for yourself/number one'
        self.assertNotIn(phrase, cards.get('look out for', ''))
        self.assertIn(phrase, cards['look out for number one'])
        self.assertIn(phrase, cards['look out for/number one'])
        pv_cards = read_records(ROOT / 'dictionary/entries-jumps/phrasal_verbs.txt')
        self.assertIn('look_1_s91', pv_cards['look out for'])

    def test_output_lookup_paths(self):
        links = {}
        for path in (ROOT / 'dictionary/entries-links').glob('*.txt'):
            for record in path.read_text(encoding='utf-8').split('</>\n'):
                if record.strip():
                    key, body = record.split('\n', 1)
                    links[key] = body.removeprefix('@@@LINK=').strip()
        expected = {
            'bias against': 'bias against/towards/in favour of',
            'bias towards': 'bias against/towards/in favour of',
            'answer a call': 'answer the phone/a call/the door',
            'answer the door': 'answer the phone/a call/the door',
            'a big hit': 'a big/smash/number 1 hit',
        }
        for key, target in expected.items():
            with self.subTest(key=key):
                self.assertEqual(links.get(key), target)
        for key in ('bias against favour of', 'clue to to', 'a big 1 hit'):
            with self.subTest(key=key):
                self.assertFalse(key in links, f'Malformed alias remains: {key}')
