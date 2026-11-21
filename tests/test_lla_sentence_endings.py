"""Reviewed LLA sentence endings and Ramses II chronology."""
from pathlib import Path
import sys
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for

# Chronology: UCL Petrie Museum, about 1279-1213 BC.
# https://www.ucl.ac.uk/museums-static/digitalegypt/chronology/ramsesii.html
CASES = [('TV companies need the ability to operate freely, with the minimum of government interference,',
  'TV companies need the ability to operate freely, with the minimum of government interference.',
  ['free', 'freely', 'liberty', 'thing']),
 ("He quickly became the country's most hated man./",
  "He quickly became the country's most hated man.",
  ['hate', 'hated', 'pet']),
 ("She knew they were arguing though she couldn't make out exactly what they were saying,",
  "She knew they were arguing though she couldn't make out exactly what they were saying.",
  ['catch', 'earshot', 'hear', 'inaudibility', 'inaudible', 'inaudibly']),
 ("Who's the officer in charge of the investigation",
  "Who's the officer in charge of the investigation?",
  ['charge', 'head', 'lead', 'manage', 'oversee', 'run', 'supervise']),
 ('He struggled on in the face of mounting debts,',
  'He struggled on in the face of mounting debts.',
  ['escalate', 'escalation', 'grow', 'increase', 'increased', 'increasing', 'mounting', 'rising']),
 ("Greg didn't like to talk about his past,",
  "Greg didn't like to talk about his past.",
  ['history', 'past', 'record']),
 ('The fighting raged without a letup through the night,',
  'The fighting raged without a letup through the night.',
  ['break', 'breathing space', 'lull', 'pause', 'respite']),
 ('Whatever trouble Eddy gets into, Mum still thinks he can do no wrong,',
  'Whatever trouble Eddy gets into, Mum still thinks he can do no wrong.',
  ['idealization', 'idealize', 'pedestal', 'perfect', 'wrong']),
 ("I'm sorry - could you say that again",
  "I'm sorry - could you say that again?",
  ['reiterate', 'reiteration', 'repeat', 'repetition', 'say']),
 ('Sir Auckland Geddes is the British ambassador to Washington,',
  'Sir Auckland Geddes is the British ambassador to Washington.',
  ['ambassador',
   'ambassadorial',
   'diplomat',
   'diplomatic',
   'diplomatically',
   'embassy',
   'represent']),
 ('Eventually the grapes will shrivel and become raisins,',
  'Eventually the grapes will shrivel and become raisins.',
  ['shrink', 'shrivel', 'shrivelled', 'small', 'smallness']),
 ("I'll come over at about 7 o'clock,",
  "I'll come over at about 7 o'clock.",
  ['around', 'come', 'descend', 'go', 'look', 'pay', 'see', 'visit']),
 ('He has a deep, reassuring voice,',
  'He has a deep, reassuring voice.',
  ['deep', 'low', 'lowness', 'resonant', 'resonantly', 'rich', 'voice']),
 ("I'd like you to work with the person sitting beside you and see if we can come up with some new "
  'ideas,',
  "I'd like you to work with the person sitting beside you and see if we can come up with some new "
  'ideas.',
  ['collaboration',
   'collectively',
   'conjunction',
   'joint',
   'jointly',
   'partnership',
   'shoulder',
   'side',
   'together',
   'with']),
 ('Ramses II, ruler of Egypt in 13,000 BC',
  'Ramses II, ruler of Egypt in the 13th century BC',
  ['President',
   'Prime Minister',
   'figurehead',
   'head of state',
   'king',
   'leader',
   'leadership',
   'queen',
   'ruler'])]

class LlaSentenceEndingTests(unittest.TestCase):
    def test_complete_examples_in_all_affected_records(self):
        source = source_for(ROOT / 'dictionary')
        for old, expected, keys in CASES:
            for key in keys:
                with self.subTest(key=key, expected=expected):
                    bodies = source.bodies(key)
                    self.assertTrue(bodies)
                    body = ''.join(bodies)
                    self.assertNotRegex(body, re.escape(old) + r'\s*</span>')
                    self.assertRegex(body, re.escape(expected) + r'\s*</span>')

    def test_complete_export_fields(self):
        text = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf-8')
        fields = [v for line in text.splitlines() for v in line.split('@@')[2::2]]
        for old, expected, keys in CASES:
            with self.subTest(expected=expected):
                self.assertNotIn(old, fields)
                self.assertEqual(1, fields.count(expected))
