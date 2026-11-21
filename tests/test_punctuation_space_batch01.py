"""Sentence-final punctuation spacing, batch one."""
from pathlib import Path
import re
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for

CASES = [('Get your receipt, attach it, and send it in .',
  'Get your receipt, attach it, and send it in.',
  ['attach', 'fasten', 'fix', 'nail', 'pin']),
 ("She gave two- or three-word answers to reporters' incessant questions .",
  "She gave two- or three-word answers to reporters' incessant questions.",
  ['constant',
   'continual',
   'continually',
   'continue',
   'endless',
   'endlessly',
   'incessant',
   'incessantly',
   'nagging',
   'never-ending',
   'perpetual',
   'perpetually',
   'persistent',
   'persistently',
   'unending',
   'unrelenting']),
 ('She snipped the thread which held the two pieces of cloth together .',
  'She snipped the thread which held the two pieces of cloth together.',
  ['cut', 'hack', 'slash', 'slit', 'snip', 'stab']),
 ('What we need is a tough and effective leader with a sense of direction .',
  'What we need is a tough and effective leader with a sense of direction.',
  ['businesslike',
   'capable',
   'capably',
   'effective',
   'effectiveness',
   'efficiency',
   'efficient',
   'efficiently',
   'productive',
   'productively',
   'run',
   'ship']),
 ("The hotel's main dining room has ample room for both dining and dancing .",
  "The hotel's main dining room has ample room for both dining and dancing.",
  ['ample', 'amply', 'enough', 'more', 'plenty'])]


class PunctuationSpaceBatchOneTests(unittest.TestCase):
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
