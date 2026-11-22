"""Reviewed LLA proper names and plural agreement, with every source copy."""
from pathlib import Path
import html
import re
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for

SOURCE_CASES = [('back',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): '),
 ('be',
  ' if something forms something else, it has physical qualities that give it a particular purpose '
  'or make it have a particular effect: '),
 ('bet',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): '),
 ('constitute',
  ' if something forms something else, it has physical qualities that give it a particular purpose '
  'or make it have a particular effect: '),
 ('dictatorship', '· the oppressive rule of Ceausescu in Romania'),
 ('event',
  '· Chess experts expected Kasparov to win the next match.football/cricket/boxing etc match: '),
 ('flutter',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): '),
 ('form',
  ' if something forms something else, it has physical qualities that give it a particular purpose '
  'or make it have a particular effect: '),
 ('gamble',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): '),
 ('gambler',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): '),
 ('gambling',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): '),
 ('game',
  '· Chess experts expected Kasparov to win the next match.football/cricket/boxing etc match: '),
 ('gamely',
  '· Chess experts expected Kasparov to win the next match.football/cricket/boxing etc match: '),
 ('government', '· the oppressive rule of Ceausescu in Romania'),
 ('junta', '· the oppressive rule of Ceausescu in Romania'),
 ('lose',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): '),
 ('make',
  ' if something forms something else, it has physical qualities that give it a particular purpose '
  'or make it have a particular effect: '),
 ('match', 'Chess experts expected Kasparov to win the next match.'),
 ('match',
  '· Chess experts expected Kasparov to win the next match.football/cricket/boxing etc match: '),
 ('money',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): '),
 ('oppressive', 'the oppressive rule of Ceausescu in Romania'),
 ('oppressive', '· the oppressive rule of Ceausescu in Romania'),
 ('oppressively', 'the oppressive rule of Ceausescu in Romania'),
 ('oppressively', '· the oppressive rule of Ceausescu in Romania'),
 ('play',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): '),
 ('police state', '· the oppressive rule of Ceausescu in Romania'),
 ('reign',
  "The team is based in a local government building, bugged during Ceausescu's reign of terror. "),
 ('represent',
  ' if something forms something else, it has physical qualities that give it a particular purpose '
  'or make it have a particular effect: '),
 ('shock', '· Later, there was a surprise appearance by Schwarzenegger himself.'),
 ('surprise', '· Later, there was a surprise appearance by Schwarzenegger himself.'),
 ('surprised', '· Later, there was a surprise appearance by Schwarzenegger himself.'),
 ('surprising', '· Later, there was a surprise appearance by Schwarzenegger himself.'),
 ('terror',
  "The team is based in a local government building, bugged during Ceausescu's reign of terror."),
 ('totalitarian', '· the oppressive rule of Ceausescu in Romania'),
 ('totalitarianism', '· the oppressive rule of Ceausescu in Romania'),
 ('tyranny', '· the oppressive rule of Ceausescu in Romania'),
 ('tyrant', 'The Romanian tyrant Ceausescu was overthrown in 1989.'),
 ('win',
  '· He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.put a bet on something '
  '(=gamble on a horse, game etc): ')]

EXPORT_CASES = [('to be something',
  'DEFINE',
  'if something forms something else, it has physical qualities that give it a particular purpose '
  'or make it have a particular effect'),
 ('to gamble', 'EXAMPLE1', 'He put £50 on Middlesbrough to beat Manchester United at odds of 3-1.'),
 ('an occasion when people compete against each other in a game',
  'EXAMPLE0',
  'Chess experts expected Kasparov to win the next match.'),
 ("a government that controls people's lives too much",
  'EXAMPLE0',
  'the oppressive rule of Ceausescu in Romania'),
 ('something that happens which surprises you',
  'EXAMPLE2',
  'Later, there was a surprise appearance by Schwarzenegger himself.')]

class LLADeepReviewTests(unittest.TestCase):
    def test_reviewed_source_fields(self):
        source = source_for(ROOT / 'dictionary')
        for key, expected in SOURCE_CASES:
            with self.subTest(key=key, expected=expected):
                bodies = source.bodies(key)
                self.assertTrue(bodies)
                self.assertTrue(any(expected in html.unescape(re.sub('<[^>]*>', '', body))
                                    for body in bodies), expected)

    def test_reviewed_export_fields(self):
        lines = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf8').splitlines()
        fields = set()
        for line in lines:
            tokens = line.split('@@')
            fields.update((tokens[0], tag, value)
                          for tag, value in zip(tokens[1::2], tokens[2::2]))
        for expected in EXPORT_CASES:
            with self.subTest(expected=expected):
                self.assertTrue(expected in fields, expected)
