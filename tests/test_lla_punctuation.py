"""Reviewed LLA punctuation and synchronized source copies."""
from pathlib import Path
import re
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for

CASES = [('Marris told the police the killing was an accident',
  'Marris told the police the killing was an accident.',
  ['accident',
   'accidental',
   'accidentally',
   'inadvertence',
   'inadvertent',
   'inadvertently',
   'mistake',
   'mistaken',
   'mistakenly',
   'unintentional',
   'unintentionally']),
 ('Four hundred years from now people will still be listening to Mozart .',
  'Four hundred years from now people will still be listening to Mozart.',
  ['after', 'from', 'in', 'now', 'within']),
 ('The latest sunrise of the winter is Friday; from then on, the dark winter mornings get brighter '
  'earlier .',
  'The latest sunrise of the winter is Friday; from then on, the dark winter mornings get brighter '
  'earlier.',
  ['after', 'from', 'now', 'past', 'start', 'then', 'thereafter']),
 ('Lee agreed with Jackson that more opportunities should be created for minorities in film .',
  'Lee agreed with Jackson that more opportunities should be created for minorities in film.',
  ['agree', 'agreement', 'concur', 'opinion', 'share', 'subscribe', 'view']),
 ('Our policy of not making concessions to terrorists remains intact .',
  'Our policy of not making concessions to terrorists remains intact.',
  ['agree', 'compromise', 'concession', 'halfway', 'meet']),
 ('Helga wrote her comments neatly in pencil .',
  'Helga wrote her comments neatly in pencil.',
  ['handwriting', 'note', 'print', 'put', 'scrawl', 'take', 'write', 'writing'])]

class LlaPunctuationTests(unittest.TestCase):
    def test_complete_sentences_in_all_source_copies(self):
        source = source_for(ROOT / 'dictionary')
        for old, expected, keys in CASES:
            for key in keys:
                with self.subTest(key=key, sentence=expected):
                    bodies = [re.sub(r'<[^>]*>', '', b.replace('\n', '')) for b in source.bodies(key)]
                    self.assertTrue(any(expected in b for b in bodies))
                    for body in bodies:
                        # Missing punctuation is a prefix of the corrected sentence.
                        if old.endswith(' .'):
                            self.assertNotIn(old, body)
                        else:
                            for match in re.finditer(re.escape(old), body):
                                self.assertEqual(body[match.end():match.end()+1], '.')

    def test_export_complete_example_fields(self):
        fields = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf-8').replace('\n', '@@').split('@@')
        for old, expected, _ in CASES:
            with self.subTest(sentence=expected):
                self.assertIn(expected, fields)
                self.assertNotIn(old, fields)
