"""Reviewed punctuation spacing batches."""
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
  ['ample', 'amply', 'enough', 'more', 'plenty']),
 ('There were about 100 people there and it was a laugh from beginning to end .',
  'There were about 100 people there and it was a laugh from beginning to end.',
  ['amusing',
   'amusingly',
   'comical',
   'comically',
   'funny',
   'hilarious',
   'hilariously',
   'hoot',
   'humorous',
   'humorously',
   'laugh',
   'light-hearted',
   'light-heartedly',
   'light-heartedness',
   'wittily',
   'wittiness',
   'witty']),
 ('The room was dark, and I bumped into the door .',
  'The room was dark, and I bumped into the door.',
  ['-basher', 'bang', 'bash', 'bump', 'collide', 'crack', 'crash', 'hit', 'knock', 'strike']),
 ('Each Monday the teacher made us recite a poem which had to be word perfect .',
  'Each Monday the teacher made us recite a poem which had to be word perfect.',
  ['heart', 'know', 'pat', 'word-perfect']),
 ("The children were seasick last time, so this time we're prepared .",
  "The children were seasick last time, so this time we're prepared.",
  ['brace', 'gear', 'prepare', 'prepared', 'psych', 'ready', 'steel', 'work']),
 ('Rapid progress has been made on the development of drugs for the treatment of Aids .',
  'Rapid progress has been made on the development of drugs for the treatment of Aids.',
  ['advance', 'come', 'go', 'headway', 'move', 'progress']),
 ('Lime is added to the liquid metal to remove all the impurities .',
  'Lime is added to the liquid metal to remove all the impurities.',
  ['impure', 'impurity', 'pure']),
 ('I started doing a crossword to pass the time .',
  'I started doing a crossword to pass the time.',
  ['busy', 'hang', 'kill', 'pass', 'spend', 'time']),
 ("Greg's pencilled the sale in for December 15 .",
  "Greg's pencilled the sale in for December 15.",
  ['pencil', 'schedule', 'time']),
 ('We hated our uncle. He was fat and ugly, with tiny eyes and a long, pointed nose .',
  'We hated our uncle. He was fat and ugly, with tiny eyes and a long, pointed nose.',
  ['grotesque',
   'grotesquely',
   'hideous',
   'hideously',
   'hideousness',
   'repulsive',
   'repulsively',
   'repulsiveness',
   'ugliness',
   'ugly',
   'unsightly']),
 ('to get more points, votes etc than an opposing team, person, or political party. Defeat is more '
  'formal than beat .',
  'to get more points, votes etc than an opposing team, person, or political party. Defeat is more '
  'formal than beat.',
  ['beat', 'better', 'defeat', 'match']),
 ('to make something bigger, for example a photograph or an image on a computer. Enlarge is more formal '
  'than blow up .',
  'to make something bigger, for example a photograph or an image on a computer. Enlarge is more formal '
  'than blow up.',
  ['big', 'blow', 'enlarge', 'expand', 'extend', 'grow', 'magnify', 'stretch']),
 ('to officially show that someone who has been blamed for something is not in fact responsible for it. '
  'Exonerate is more formal than clear .',
  'to officially show that someone who has been blamed for something is not in fact responsible for it. '
  'Exonerate is more formal than clear.',
  ['blame', 'clear', 'exonerate', 'exoneration']),
 ('use this when you think that something may happen or may be true, but you are not sure. Perhaps is '
  'more formal than maybe .',
  'use this when you think that something may happen or may be true, but you are not sure. Perhaps is '
  'more formal than maybe.',
  ['chance',
   'conceivable',
   'conceivably',
   'could',
   'know',
   'may',
   'maybe',
   'might',
   'never',
   'perhaps',
   'possible',
   'possibly',
   'who',
   'you']),
 ('to move gradually closer to a person, place, or thing. Approach is more formal than get near and get '
  'close .',
  'to move gradually closer to a person, place, or thing. Approach is more formal than get near and get '
  'close.',
  ['approach', 'close', 'closeness', 'draw', 'near', 'nearness']),
 ('use this to say that someone does not organize their work, life etc very well. Not very organized is '
  'not as strong as disorganized .',
  'use this to say that someone does not organize their work, life etc very well. Not very organized is '
  'not as strong as disorganized.',
  ['disorganized', 'organize', 'organized', 'together']),
 ('if a building is located/situated in a particular street, town, or area, it is in that place. Be '
  'located/situated is more formal than be .',
  'if a building is located/situated in a particular street, town, or area, it is in that place. Be '
  'located/situated is more formal than be.',
  ['based', 'be', 'place', 'situated', 'stand']),
 ('Unsure and uncertain are more formal than not sure and not certain .',
  'Unsure and uncertain are more formal than not sure and not certain.',
  ['certain', 'doubt', 'know', 'sure', 'sureness', 'uncertain', 'uncertainly', 'unsure', 'wonder']),
 ('if you are in the right ballpark , what you have guessed is not exactly correct, but is close to '
  'being correct',
  'if you are in the right ballpark, what you have guessed is not exactly correct, but is close to '
  'being correct',
  ['about', 'kind', 'less', 'more', 'roughly']),
 ('if someone says yes , they agree to do what you have asked or invited them to do',
  'if someone says yes, they agree to do what you have asked or invited them to do',
  ['accept', 'agree', 'offer', 'say', 'take', 'yes']),
 ('if a suggestion, proposal etc is carried , most of the people at an official meeting vote in favour '
  'of it and it is accepted',
  'if a suggestion, proposal etc is carried, most of the people at an official meeting vote in favour '
  'of it and it is accepted',
  ['accept',
   'approve',
   'carry',
   'pass',
   'ratification',
   'ratify',
   'rubber-stamp',
   'uphold',
   'upholder']),
 ('if you do something by mistake , you intend to do one thing, but you accidentally do something else '
  'instead',
  'if you do something by mistake, you intend to do one thing, but you accidentally do something else '
  'instead',
  ['accident', 'accidental', 'mistake', 'mistaken', 'mistakenly', 'unintentional', 'unintentionally'])]


class PunctuationSpaceBatchOneTests(unittest.TestCase):
    def test_complete_sentences_in_all_source_copies(self):
        source = source_for(ROOT / 'dictionary')
        for old, expected, keys in CASES:
            for key in keys:
                with self.subTest(key=key, sentence=expected):
                    bodies = [re.sub(r'<[^>]*>', '', b.replace('\n', '')) for b in source.bodies(key)]
                    self.assertTrue(any(expected in b for b in bodies))
                    for body in bodies:
                        self.assertNotIn(old, body)

    def test_export_complete_example_fields(self):
        fields = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf-8').replace('\n', '@@').split('@@')
        for old, expected, _ in CASES:
            with self.subTest(sentence=expected):
                self.assertIn(expected, fields)
                self.assertNotIn(old, fields)
