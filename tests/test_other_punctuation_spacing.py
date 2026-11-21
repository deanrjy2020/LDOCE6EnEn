"""Reviewed semicolon, exclamation and question spacing."""
from pathlib import Path
import re
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for
CASES = [(' use this when you are giving an example or a series of examples. In British English, people usually '
  'write eg ; in American English people usually write e.g.: ',
  ' use this when you are giving an example or a series of examples. In British English, people usually '
  'write eg; in American English people usually write e.g.: ',
  ['e.g.', 'example', 'illustration', 'instance', 'like', 'name', 'point', 'such', 'take', 'way']),
 ('(1850–1917)  also known as Mother Cabrini ; a Roman Catholic nun (=a member of a group of religious '
  'women), who was born in Italy but lived in the US, and who built schools, hospitals, and convents '
  '(=buildings where nuns live) in many US cities. She became the first US citizen to be named a saint. Many '
  'churches and other institutions are named after her.',
  '(1850–1917)  also known as Mother Cabrini; a Roman Catholic nun (=a member of a group of religious '
  'women), who was born in Italy but lived in the US, and who built schools, hospitals, and convents '
  '(=buildings where nuns live) in many US cities. She became the first US citizen to be named a saint. Many '
  'churches and other institutions are named after her.',
  ['Cabrini, St Frances Xavier']),
 ("I need a clean copy ; don't send a fax.",
  "I need a clean copy; don't send a fax.",
  ['clean', 'cleanness', 'copy']),
 ("If you're in a bad mood, forget it ; don't try and train your dog then.",
  "If you're in a bad mood, forget it; don't try and train your dog then.",
  ['forget', 'it']),
 ("· 'Bye love ! Take care.' 'You too! Bye!'", "· 'Bye love! Take care.' 'You too! Bye!'", ['goodbye']),
 ('· How did you get that tear in your jacket ?',
  '· How did you get that tear in your jacket?',
  ['ladder', 'rip', 'tear']),
 ("· I've had a really bad day !", "· I've had a really bad day!", ['bad', 'badness', 'day']),
 ('· Is the tide going out or coming in ?',
  '· Is the tide going out or coming in?',
  ['bay', 'gulf', 'sea', 'tide', 'wave']),
 ("· Look, I'll do the dishes when I've finished writing this letter. Just stop going on at me !go on at "
  'somebody to do something: ',
  "· Look, I'll do the dishes when I've finished writing this letter. Just stop going on at me!go on at "
  'somebody to do something: ',
  ['ask', 'go', 'nag', 'pester']),
 ('· Monday morning? Feeling glum ?',
  '· Monday morning? Feeling glum?',
  ['dejected',
   'dejectedly',
   'dejection',
   'downcast',
   'gloomily',
   'gloomy',
   'glum',
   'glumly',
   'glumness',
   'homesick',
   'homesickness',
   'miserable',
   'miserably',
   'mournful',
   'mournfully',
   'sad',
   'unhappiness',
   'unhappy',
   'upset',
   'wistful',
   'wistfully',
   'wistfulness']),
 ("· Selina's off today? Then can you ask her to phone me when she's back in the office ?be off "
  'work/school: ',
  "· Selina's off today? Then can you ask her to phone me when she's back in the office?be off work/school: ",
  ['absent', 'away', 'missing', 'there'])]
EXPORT_CASES = [("Look, I'll do the dishes when I've finished writing this letter. Just stop going on at me !",
  "Look, I'll do the dishes when I've finished writing this letter. Just stop going on at me!"),
 ('use this when you are giving an example or a series of examples. In British English, people usually write '
  'eg ; in American English people usually write e.g.',
  'use this when you are giving an example or a series of examples. In British English, people usually write '
  'eg; in American English people usually write e.g.'),
 ('Monday morning? Feeling glum ?', 'Monday morning? Feeling glum?'),
 ('How did you get that tear in your jacket ?', 'How did you get that tear in your jacket?'),
 ("Selina's off today? Then can you ask her to phone me when she's back in the office ?",
  "Selina's off today? Then can you ask her to phone me when she's back in the office?")]

class OtherPunctuationSpacingTests(unittest.TestCase):
    def test_representative_contexts_and_all_their_copies(self):
        source = source_for(ROOT / 'dictionary')
        for old, expected, keys in CASES:
            for key in keys:
                with self.subTest(key=key, sentence=expected):
                    bodies = [re.sub(r'<[^>]*>', '', b.replace('\n', '')) for b in source.bodies(key)]
                    self.assertTrue(any(expected in b for b in bodies))
                    for body in bodies:
                        self.assertNotIn(old, body)

    def test_export_fields(self):
        fields = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf-8').replace('\n', '@@').split('@@')
        for old, expected in EXPORT_CASES:
            with self.subTest(sentence=expected):
                self.assertIn(expected, fields)
                self.assertNotIn(old, fields)
