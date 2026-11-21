"""Comma spacing across definitions, examples and display headings."""
from pathlib import Path
import re
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for
CASES = [(' if you call someone or something a particular name for short , you call them by a name that is a shorter '
  'way of saying their real name: ',
  ' if you call someone or something a particular name for short, you call them by a name that is a shorter '
  'way of saying their real name: ',
  ['abbreviate', 'abbreviation', 'short', 'shortness', 'stand']),
 (' if soldiers, the police etc take someone away , they force that person to go with them: take somebody '
  'away: ',
  ' if soldiers, the police etc take someone away, they force that person to go with them: take somebody '
  'away: ',
  ['abduct', 'abductee', 'abduction', 'abductor', 'hostage', 'kidnap', 'kidnapper', 'kidnapping', 'take']),
 (' something that is unbearable , such as a pain or a bad situation, is too bad for you to deal with or '
  'live with: ',
  ' something that is unbearable, such as a pain or a bad situation, is too bad for you to deal with or live '
  'with: ',
  ['abide',
   'handle',
   'intolerable',
   'intolerably',
   'stand',
   'stomach',
   'take',
   'unacceptable',
   'unacceptably',
   'unbearable',
   'unbearably']),
 (' if you do something as best you can , especially something difficult or unpleasant, you try as hard as '
  'you can to do it because you cannot change the situation: ',
  ' if you do something as best you can, especially something difficult or unpleasant, you try as hard as '
  'you can to do it because you cannot change the situation: ',
  ['ability', 'all', 'best', 'pull', 'shot', 'try', 'utmost']),
 ('People over age 65 who work get fewer benefits and, to add insult to injury , they have to pay more in '
  'taxes.',
  'People over age 65 who work get fewer benefits and, to add insult to injury, they have to pay more in '
  'taxes.',
  ['add', 'injury', 'insult']),
 (' especially American English , flat British English',
  ' especially American English, flat British English',
  ['apartment', 'condominium', 'house']),
 ('· Despite his air of blasé , there was something childlike and curious about Andy Warhol.blasé about: ',
  '· Despite his air of blasé, there was something childlike and curious about Andy Warhol.blasé about: ',
  ['apathetic',
   'apathetically',
   'blase',
   'casual',
   'casually',
   'casualness',
   'indifferent',
   'indifferently',
   'nonchalance',
   'nonchalant',
   'nonchalantly',
   'offhand',
   'offhandedly',
   'offhandedness',
   'unconcerned',
   'unconcernedly']),
 ('He became famous, as it were , for never having a hit record.',
  'He became famous, as it were, for never having a hit record.',
  ['as', 'it']),
 ('· Teachers need to be strict , but also fair.strict with: ',
  '· Teachers need to be strict, but also fair.strict with: ',
  ['authoritarian',
   'authoritarianism',
   'disciplinarian',
   'firm',
   'firmly',
   'firmness',
   'harsh',
   'harshly',
   'harshness',
   'stern',
   'sternly',
   'sternness',
   'stickler',
   'strict',
   'strictness',
   'tough',
   'toughly',
   'toughness']),
 ('apartment especially American English , flat British English',
  'apartment especially American English, flat British English',
  ['house']),
 ("Swithin, SaintSwith·in, Saint , Swithun /ˈswɪðɪn/   → Saint Swithin's Day",
  "Swithin, SaintSwith·in, Saint, Swithun /ˈswɪðɪn/   → Saint Swithin's Day",
  ['Swithin, Saint']),
 ('Two Thousand Guineas, theˌTwo Thousand ˈGuineas, the , 2000 Guineas  ',
  'Two Thousand Guineas, theˌTwo Thousand ˈGuineas, the, 2000 Guineas  ',
  ['Two Thousand Guineas'])]
EXPORT_CASES = [('if you do something unintentionally , especially something bad, you do it even though you do not intend '
  'to do it',
  'if you do something unintentionally, especially something bad, you do it even though you do not intend to '
  'do it'),
 ('if you look at, point at, or speak to someone accusingly , you do it in a way that shows you think they '
  'have done something bad',
  'if you look at, point at, or speak to someone accusingly, you do it in a way that shows you think they '
  'have done something bad'),
 ('if someone is on trial , they have been accused of a serious crime in a court of law, and the court will '
  'judge whether they are guilty',
  'if someone is on trial, they have been accused of a serious crime in a court of law, and the court will '
  'judge whether they are guilty'),
 ('if someone is in the dock , they are in a court of law because they have been accused of a crime',
  'if someone is in the dock, they are in a court of law because they have been accused of a crime'),
 ('in real life , as opposed to what happens in films or stories',
  'in real life, as opposed to what happens in films or stories'),
 ('if a person, animal, or plant reaches maturity , they have grown or developed completely',
  'if a person, animal, or plant reaches maturity, they have grown or developed completely'),
 ('if something is ahead of its time , it is new and very different from other things of a similar type - '
  'use this especially about things that people do not understand or like at first, but later realize how '
  'good they are',
  'if something is ahead of its time, it is new and very different from other things of a similar type - use '
  'this especially about things that people do not understand or like at first, but later realize how good '
  'they are'),
 ('if someone is at an advantage , they have experience or qualities which make them more likely to succeed '
  'in doing something or more likely to do something well',
  'if someone is at an advantage, they have experience or qualities which make them more likely to succeed '
  'in doing something or more likely to do something well')]

class CommaSpacingTests(unittest.TestCase):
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
