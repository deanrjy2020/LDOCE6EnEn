"""Keep reviewed LLA examples synchronized across dictionary copies and export."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for
from extract_lla import get_lla_blocks, _parse_lla_block


CASES = (
    ('conference convention gathering meet meeting summit'.split(),
     'a meeting in order to discuss something', 'convention',
     "Lofgren told a convention of church activists that she wanted the money to be spent on local children's facilities.",
     'an annual convention of the world bank'),
    ('degree extent great greatness more'.split(),
     'more than someone or something else', 'higher',
     "Janette's SAT scores were higher than anyone else's.",
     'We tried to calculate the effect of a higher minimum wage on employment and hours worked.'),
    ('demonstrator movement pacifist peace peace-loving protester'.split(),
     'someone who is against war', 'peace protester/demonstrator',
     'Some 40,000 peace demonstrators gathered in Bonn yesterday to protest against the bombing.',
     'Peace protesters broke into the Administration building and occupied it for six days.'),
    ('drawing illustration landscape nude painting picture portrait poster sketch study'.split(),
     'a picture that you paint or draw', 'drawing',
     "The classroom was bright and cheerful, with children's drawings on the walls.",
     "On the wall was a drawing of a woman's head by Matisse."),
    ('easy hair let loosen relax relaxed unwind'.split(),
     'to relax', 'unwind',
     'The world motocross champion likes nothing better than unwinding in front of the TV.',
     'After a couple of drinks, Tom began to unwind.'),
    (['reprisal', 'revenge', 'revengeful', 'tit for tat', 'vendetta', 'vengeance'],
     'action that is taken in order to punish someone who has harmed or offended you', 'vengeance',
     "Nothing can justify the gunmen's senseless acts of vengeance.",
     "Her desire for vengeance led her to shoot her daughter's murderer."),
)


class LlaTtsSpellingTests(unittest.TestCase):
    def test_examples_and_neighbors_in_every_source_copy(self):
        source = source_for(ROOT / 'dictionary')
        for keys, topic, phrase, expected, neighbor in CASES:
            for key in keys:
                with self.subTest(key=key, phrase=phrase):
                    matches = []
                    for body in source.bodies(key):
                        for block in get_lla_blocks(body.replace('\n', '')):
                            for section in _parse_lla_block(block):
                                if section['topic'] == topic:
                                    matches.extend(p for p in section['phrases'] if p['phrase'] == phrase)
                    self.assertTrue(matches)
                    for match in matches:
                        examples = [text for kind, text in match['items'] if kind == 'example']
                        self.assertIn(expected, examples)
                        self.assertIn(neighbor, examples)

    def test_export_examples_stay_in_their_sections(self):
        lines = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf-8').splitlines()
        for _, topic, phrase, expected, neighbor in CASES:
            with self.subTest(topic=topic):
                matches = [line for line in lines if line.split('@@')[0] == topic]
                self.assertEqual(len(matches), 1)
                fields = matches[0].split('@@')
                active = None
                examples = []
                for tag, value in zip(fields[1::2], fields[2::2]):
                    if tag.startswith('PHRASE'):
                        active = value
                    elif tag.startswith('EXAMPLE') and active == phrase:
                        examples.append(value)
                self.assertIn(expected, examples)
                self.assertIn(neighbor, examples)

    def test_other_dictionary_example_possessives(self):
        source = source_for(ROOT / 'dictionary')
        self.assertTrue(any("from children's toys to office stationery." in b for b in source.bodies('retail')))
        for key in ('convention', 'drawing', 'vengeance', 'unwind'):
            for body in source.bodies(key):
                for old in ("childrens'", "gunmens'", 'motorcross'):
                    self.assertNotIn(old, body)
