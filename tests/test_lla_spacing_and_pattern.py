"""Reviewed LLA spacing and something adjective regressions."""
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for
from extract_lla import _parse_lla_block, get_lla_blocks

CASES = [('if the novelty wears off,something that was new and interesting for a short time is no longer '
  'interesting',
  'if the novelty wears off, something that was new and interesting for a short time is no longer '
  'interesting',
  [('bored', 1), ('boring', 1), ('novelty', 1)]),
 ('Despite opposition,the government is pressing on with its welfare reforms.',
  'Despite opposition, the government is pressing on with its welfare reforms.',
  [('continue', 1),
   ('keep', 1),
   ('persevere', 1),
   ('persevering', 1),
   ('press', 1),
   ('soldier', 1),
   ('stick', 1),
   ('undaunted', 1)]),
 ('if you tried to do something in vain, or if your efforts were in vain,you completely failed '
  'after a lot of effort',
  'if you tried to do something in vain, or if your efforts were in vain, you completely failed '
  'after a lot of effort',
  [('blank', 1),
   ('draw', 1),
   ('fail', 2),
   ('failure', 1),
   ('nothing', 1),
   ('nowhere', 1),
   ('vain', 1),
   ('vainly', 1)]),
 ('if a marriage or other relationship goes wrong, or something about it goes wrong,something '
  'happens or changes to make it fail after it had started well',
  'if a marriage or other relationship goes wrong, or something about it goes wrong, something '
  'happens or changes to make it fail after it had started well',
  [('fail', 2), ('wrong', 1)]),
 ("If you don't agree with the result etc,you can appeal to the board of examiners.",
  "If you don't agree with the result etc, you can appeal to the board of examiners.",
  [('board', 1),
   ('committee', 1),
   ('crew', 1),
   ('group', 2),
   ('panel', 1),
   ('team', 1),
   ('unit', 1),
   ('working group', 1)]),
 ("I'll have another coffee,and then I must dash.",
  "I'll have another coffee, and then I must dash.",
  [('dash', 1), ('fly', 1), ('leave', 2), ('off', 1), ('track', 1)]),
 ('if a crowd scatters,the people in the crowd leave quickly in different directions, especially '
  'because they are frightened',
  'if a crowd scatters, the people in the crowd leave quickly in different directions, especially '
  'because they are frightened',
  [('disperse', 1), ('leave', 2), ('scatter', 1)]),
 ('if a group of people walk in step,they walk at the same speed and move their feet forward at '
  'exactly the same time',
  'if a group of people walk in step, they walk at the same speed and move their feet forward at '
  'exactly the same time',
  [('march', 1), ('step', 1), ('walk', 2)]),
 ('Why do you want to get married on the 13th?Thirteen is such an unlucky number.',
  'Why do you want to get married on the 13th? Thirteen is such an unlucky number.',
  [('luck', 1), ('unluckily', 1), ('unlucky', 1)]),
 ('something something adjective',
  'something adjective',
  [('artefact', 1),
   ('article', 1),
   ('artifact', 1),
   ('item', 1),
   ('object', 1),
   ('something', 1),
   ('thing', 1)])]

class LlaSpacingAndPatternTests(unittest.TestCase):
    def test_reviewed_sentences_in_every_source_copy(self):
        source = source_for(ROOT / 'dictionary')
        for old, expected, records in CASES:
            for key, count in records:
                with self.subTest(key=key, expected=expected):
                    bodies = source.bodies(key)
                    self.assertTrue(bodies)
                    text = re.sub(r'<[^>]+>', '', ''.join(bodies))
                    self.assertNotIn(old, text)
                    self.assertEqual(count, text.count(expected))

    def test_reviewed_export_fields(self):
        lines = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf-8').splitlines()
        fields = [value for line in lines for value in line.split('@@')[2::2]]
        for old, expected, records in CASES:
            with self.subTest(expected=expected):
                self.assertNotIn(old, fields)
                self.assertEqual(1, fields.count(expected))

    def test_something_pattern_owns_its_examples(self):
        source = source_for(ROOT / 'dictionary')
        for key, count in CASES[-1][2]:
            found = 0
            for body in source.bodies(key):
                for block in get_lla_blocks(body.replace('\n', '')):
                    for section in _parse_lla_block(block):
                        if section['topic'] != 'a thing':
                            continue
                        phrase = next(p for p in section['phrases'] if p['phrase'] == 'something')
                        items = phrase['items']
                        with self.subTest(key=key):
                            self.assertIn(('form', 'something adjective'), items)
                            index = items.index(('form', 'something adjective'))
                            self.assertEqual([
                                ('example', 'Do you want to hear something really funny?'),
                                ('example', 'He wanted to get her something special, something expensive.'),
                                ('form', 'something else'),
                            ], items[index + 1:index + 4])
                        found += 1
            self.assertEqual(count, found, key)
