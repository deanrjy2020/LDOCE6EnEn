"""Regressions for the reviewed second LLA content audit."""
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for

SOURCE_CASES = ((' an attempt to find out about a subject that is important to the public, especially politics, '
  'by asking many people a set of question about how they feel about it: ',
  ' an attempt to find out about a subject that is important to the public, especially politics, '
  'by asking many people a set of questions about how they feel about it: ',
  ['around', 'ask', 'canvass', 'canvasser', 'poll', 'survey']),
 (' say this when you think it is extremely likely that something will happen or has happened: '
  "(it's)ten to one (that): ",
  ' say this when you think it is extremely likely that something will happen or has happened: '
  "(it's) ten to one (that): ",
  ['almost', 'certain', 'likely', 'more', 'probability', 'probably', 'ten']),
 ('At the outset of his presidency, Mitterand was a leader seemingly out of step with the '
  'rightward drift of the West.',
  'At the outset of his presidency, Mitterrand was a leader seemingly out of step with the '
  'rightward drift of the West.',
  ['out', 'rightward', 'step']),
 ("But Mitterand accepted the situation, appointing the conservatives' leader, Jacques Chirac, as "
  'premier.',
  "But Mitterrand accepted the situation, appointing the conservatives' leader, Jacques Chirac, as "
  'premier.',
  ['premier']),
 ('Gaugin is famous for his paintings of native women on the Pacific island of Tahiti.',
  'Gauguin is famous for his paintings of native women on the Pacific island of Tahiti.',
  ['painting']),
 ('He contrived a meeting between his mother and her ex- husband.',
  'He contrived a meeting between his mother and her ex-husband.',
  ['contrive']),
 ('He met Saleh after a memorial ceremony for former president Francois Mitterand.',
  'He met Saleh after a memorial ceremony for former president Francois Mitterrand.',
  ['memorial']),
 ("His catchphrases like'What a peach of a shot' and 'That's a dream of a pass' are now part of "
  'tennis language.',
  "His catchphrases like 'What a peach of a shot' and 'That's a dream of a pass' are now part of "
  'tennis language.',
  ['catchphrase']),
 ('Mitterand drew France closer to the European union and to Germany, its former foe.',
  'Mitterrand drew France closer to the European union and to Germany, its former foe.',
  ['foe']),
 ('T- shirts are easy to produce, requiring little initial outlay and a minimum of time and '
  'effort.',
  'T-shirts are easy to produce, requiring little initial outlay and a minimum of time and effort.',
  ['outlay']),
 ('That year Sam enroled for law studies in Cape Town.',
  'That year Sam enrolled for law studies in Cape Town.',
  ['enrol']),
 ('Thousands of French citizens, many weeping openly, bade a silent farewell to Mitterand.',
  'Thousands of French citizens, many weeping openly, bade a silent farewell to Mitterrand.',
  ['weep']),
 ("Tim's a very economical person,. He always looks around for the best buys.",
  "Tim's a very economical person. He always looks around for the best buys.",
  ['economical']),
 ('·  For the latest information visit the German National Tourist Office website at '
  'htt//www.germany-tourism.de.',
  '·  For the latest information visit the German National Tourist Office website at '
  'http://www.germany-tourism.de.',
  ['latest', 'recently', 'up-to-date', 'up-to-the-minute']),
 ('· Be careful not to get any of that bleach on your clothes.be careful(that) you do something ',
  '· Be careful not to get any of that bleach on your clothes.be careful (that) you do something ',
  ['careful', 'carefulness', 'look', 'mind', 'watch']),
 ("· Brown said his rival's comments were just sour grapes..",
  "· Brown said his rival's comments were just sour grapes.",
  ['jealous', 'jealousy', 'sour', 'sourly', 'sourness']),
 ("· Brown said his rival's comments were just sour grapes.. ",
  "· Brown said his rival's comments were just sour grapes. ",
  ['envious', 'enviously']),
 ("· Brown said his rival's comments were just sour grapes.. Collocations",
  "· Brown said his rival's comments were just sour grapes. Collocations",
  ['envy']),
 ("· But Mitterand accepted the situation, appointing the conservatives' leader, Jacques Chirac, "
  'as premier.',
  "· But Mitterrand accepted the situation, appointing the conservatives' leader, Jacques Chirac, "
  'as premier.',
  ['appoint', 'appointee']),
 ('· David had appaling exam results at school despite his obvious intelligence.',
  '· David had appalling exam results at school despite his obvious intelligence.',
  ['GPA', 'grade', 'grade point average', 'mark', 'result', 'score']),
 ('· Everybody would prefer a lower rate of tax, but that that is a non-starter economically.',
  '· Everybody would prefer a lower rate of tax, but that is a non-starter economically.',
  ['cause',
   'doom',
   'doomed',
   'fail',
   'lost',
   'point',
   'pointless',
   'pointlessly',
   'pointlessness',
   'waste']),
 ('· Gaugin is famous for his paintings of native women on the Pacific island of Tahiti.do a '
  'painting: ',
  '· Gauguin is famous for his paintings of native women on the Pacific island of Tahiti.do a '
  'painting: ',
  ['drawing',
   'illustration',
   'landscape',
   'nude',
   'painting',
   'picture',
   'portrait',
   'poster',
   'sketch',
   'study']),
 ('· He contrived a meeting between his mother and her ex- husband.',
  '· He contrived a meeting between his mother and her ex-husband.',
  ['arrange', 'contrive', 'engineer', 'orchestrate', 'orchestration', 'stage-manage']),
 ("· His catchphrases like'What a peach of a shot' and 'That's a dream of a pass' are now part of "
  'tennis language.',
  "· His catchphrases like 'What a peach of a shot' and 'That's a dream of a pass' are now part of "
  'tennis language.',
  ['buzzword',
   'catchphrase',
   'cliche',
   'cliched',
   'motto',
   'platitude',
   'platitudinous',
   'proverb',
   'quotation',
   'saying',
   'slogan',
   'word']),
 ("· Let's ask Jean to come tonight.. It might do her good to meet some new people.do somebody the "
  'world of good (=make you feel a lot better): ',
  "· Let's ask Jean to come tonight. It might do her good to meet some new people.do somebody the "
  'world of good (=make you feel a lot better): ',
  ['beneficial',
   'beneficially',
   'good',
   'health',
   'healthful',
   'healthily',
   'healthiness',
   'healthy',
   'nourishing',
   'nutritious',
   'unhealthily',
   'unhealthy',
   'wholesome',
   'wholesomeness']),
 ('· Mitterand drew France closer to the European union and to Germany, its former foe.friend or '
  'foe: ',
  '· Mitterrand drew France closer to the European union and to Germany, its former foe.friend or '
  'foe: ',
  ['adversary', 'enemy', 'foe', 'hostile']),
 ('· President Mitterand continued to be very active in foreign policy, but allowed the premier to '
  'control the domestic policy agenda.',
  '· President Mitterrand continued to be very active in foreign policy, but allowed the premier '
  'to control the domestic policy agenda.',
  ['agenda']),
 ('· Scribner will bring out a memoir by Candace Gringritch in the autumn. ',
  '· Scribner will bring out a memoir by Candace Gingrich in the autumn. ',
  ['bring', 'publish']),
 ('· She gained a degree in both languages and subsequently enroled in our course.',
  '· She gained a degree in both languages and subsequently enrolled in our course.',
  ['degree', 'gain']),
 ('· T- shirts are easy to produce, requiring little initial outlay and a minimum of time and '
  'effort.',
  '· T-shirts are easy to produce, requiring little initial outlay and a minimum of time and '
  'effort.',
  ['budget', 'expenditure', 'outgoings', 'outlay', 'spending']),
 ('· That year Sam enroled for law studies in Cape Town.',
  '· That year Sam enrolled for law studies in Cape Town.',
  ['enter', 'sign', 'signer']),
 ('· That year Sam enroled for law studies in Cape Town. Collocations',
  '· That year Sam enrolled for law studies in Cape Town. Collocations',
  ['compete', 'enrol']),
 ('· The area has miles of unspoiled sandy beaches..the beach: ',
  '· The area has miles of unspoiled sandy beaches.the beach: ',
  ['beach', 'coast', 'coastline', 'ground', 'land', 'sea', 'seaside', 'shore']),
 ('· Thousands of French citizens, many weeping openly, bade a silent farewell to Mitterand.weep '
  'with emotion/grief/joy etc: ',
  '· Thousands of French citizens, many weeping openly, bade a silent farewell to Mitterrand.weep '
  'with emotion/grief/joy etc: ',
  ['bawl', 'cry', 'sniffle', 'snivel', 'sob', 'tear', 'water', 'weep', 'whimper']),
 ("· Tim's a very economical person,. He always looks around for the best buys.",
  "· Tim's a very economical person. He always looks around for the best buys.",
  ['careful',
   'carefulness',
   'economical',
   'frugal',
   'frugality',
   'frugally',
   'thriftily',
   'thriftiness',
   'thrifty']),
 ('· When the lecture was finally ovr, the students made a break for the exit.make a '
  'run/dash/break for it (=try to escape): ',
  '· When the lecture was finally over, the students made a break for the exit.make a '
  'run/dash/break for it (=try to escape): ',
  ['bound', 'break', 'charge', 'dash', 'run', 'sprint', 'tear', 'trot']))

EXPORT_CASES = (('to ask several people questions',
  'poll',
  'DEFINE',
  'an attempt to find out about a subject that is important to the public, especially politics, by '
  'asking many people a set of question about how they feel about it',
  'an attempt to find out about a subject that is important to the public, especially politics, by '
  'asking many people a set of questions about how they feel about it'),
 ('certain to fail',
  'non-starter',
  'EXAMPLE0',
  'Everybody would prefer a lower rate of tax, but that that is a non-starter economically.',
  'Everybody would prefer a lower rate of tax, but that is a non-starter economically.'),
 ('a letter or number that shows how well a student has done',
  'results',
  'EXAMPLE0',
  'David had appaling exam results at school despite his obvious intelligence.',
  'David had appalling exam results at school despite his obvious intelligence.'),
 ('to run',
  'make a run/dash/break for',
  'EXAMPLE1',
  'When the lecture was finally ovr, the students made a break for the exit.',
  'When the lecture was finally over, the students made a break for the exit.'),
 ('to take part in a competition, exam, course etc',
  'enrol',
  'EXAMPLE0',
  'That year Sam enroled for law studies in Cape Town.',
  'That year Sam enrolled for law studies in Cape Town.'),
 ('words for describing news or information that is recent',
  'latest',
  'EXAMPLE1',
  'For the latest information visit the German National Tourist Office website at '
  'htt//www.germany-tourism.de.',
  'For the latest information visit the German National Tourist Office website at '
  'http://www.germany-tourism.de.'),
 ('to carefully or secretly arrange something',
  'contrive',
  'EXAMPLE0',
  'He contrived a meeting between his mother and her ex- husband.',
  'He contrived a meeting between his mother and her ex-husband.'),
 ('what you say when warning someone to be careful',
  'be careful',
  'THESPROPFORM4',
  'be careful(that) you do something',
  'be careful (that) you do something'),
 ('very likely to happen or be true',
  'ten to one',
  'THESPROPFORM0',
  "(it's)ten to one (that)",
  "(it's) ten to one (that)"),
 ('the amount that you spend',
  'outlay',
  'EXAMPLE0',
  'T- shirts are easy to produce, requiring little initial outlay and a minimum of time and '
  'effort.',
  'T-shirts are easy to produce, requiring little initial outlay and a minimum of time and '
  'effort.'),
 ('a phrase or sentence that is well-known or often used',
  'catchphrase',
  'EXAMPLE1',
  "His catchphrases like'What a peach of a shot' and 'That's a dream of a pass' are now part of "
  'tennis language.',
  "His catchphrases like 'What a peach of a shot' and 'That's a dream of a pass' are now part of "
  'tennis language.'),
 ('to produce a book',
  'bring out',
  'EXAMPLE1',
  'Scribner will bring out a memoir by Candace Gringritch in the autumn.',
  'Scribner will bring out a memoir by Candace Gingrich in the autumn.'),
 ('a picture that you paint or draw',
  'painting',
  'EXAMPLE1',
  'Gaugin is famous for his paintings of native women on the Pacific island of Tahiti.',
  'Gauguin is famous for his paintings of native women on the Pacific island of Tahiti.'),
 ('to cry',
  'weep',
  'EXAMPLE0',
  'Thousands of French citizens, many weeping openly, bade a silent farewell to Mitterand.',
  'Thousands of French citizens, many weeping openly, bade a silent farewell to Mitterrand.'),
 ('someone you are fighting against, especially in a war',
  'foe',
  'EXAMPLE0',
  'Mitterand drew France closer to the European union and to Germany, its former foe.',
  'Mitterrand drew France closer to the European union and to Germany, its former foe.'),
 ('something that makes or keeps you healthy',
  'do somebody good',
  'EXAMPLE1',
  "Let's ask Jean to come tonight.. It might do her good to meet some new people.",
  "Let's ask Jean to come tonight. It might do her good to meet some new people."),
 ('because you want something that someone else has',
  'sour grapes',
  'EXAMPLE0',
  "Brown said his rival's comments were just sour grapes..",
  "Brown said his rival's comments were just sour grapes."),
 ('land at the edge of water',
  'beach',
  'EXAMPLE0',
  'The area has miles of unspoiled sandy beaches..',
  'The area has miles of unspoiled sandy beaches.'),
 ('someone who spends money carefully',
  'economical',
  'EXAMPLE1',
  "Tim's a very economical person,. He always looks around for the best buys.",
  "Tim's a very economical person. He always looks around for the best buys."))


class LlaReviewedContentTests(unittest.TestCase):
    def test_all_source_copies_keep_corrected_text_and_context(self):
        source = source_for(ROOT / 'dictionary')
        for old, expected, keys in SOURCE_CASES:
            for key in keys:
                with self.subTest(key=key, expected=expected):
                    bodies = [re.sub(r'<[^>]*>', '', b.replace('\n', '')) for b in source.bodies(key)]
                    self.assertTrue(any(expected in b for b in bodies))
                    for body in bodies:
                        self.assertNotIn(old, body)

    def test_export_content_in_intended_phrase(self):
        lines = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf-8').splitlines()
        for topic, phrase, tag, old, expected in EXPORT_CASES:
            with self.subTest(topic=topic, phrase=phrase):
                found = []
                for line in lines:
                    fields = line.split('@@')
                    if fields[0] != topic:
                        continue
                    active = None
                    for label, value in zip(fields[1::2], fields[2::2]):
                        if label.startswith('PHRASE'):
                            active = value
                        elif active == phrase and label == tag:
                            found.append(value)
                self.assertIn(expected, found)
                self.assertNotIn(old, found)

    def test_valid_repetition_and_deferred_definition_preserved(self):
        text = (ROOT / 'dictionary/lla/extracted_lla.txt').read_text(encoding='utf-8')
        self.assertIn('She had had enough of all her quarrelsome relatives.', text)
        self.assertIn('you mean that that person should make the decision', text)
        self.assertIn('especially when this is quite old or be doing a particular activity', text)
