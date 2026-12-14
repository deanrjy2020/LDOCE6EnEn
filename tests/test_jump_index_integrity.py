from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

from build_dictionary import _merge_jump_files, build_dictionary, sort_same_entry_reflines, validate_redirects
from content_test_source import source_for
from dictionary_tools import split_dictionary
from lookup_keys import auxiliary_records, lookup_key
from repair_slash_aliases import plan


class JumpIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.project = ROOT / 'dictionary'
        cls.cards = {}
        for path in (cls.project / 'entries-jumps').glob('*.txt'):
            for key, body in auxiliary_records(path):
                folded = key.casefold()
                cls.cards[folded] = cls.cards.get(folded, '') + body
        cls.link_files = sorted((cls.project / 'entries-links').glob('*.txt'))
        cls.redirects = {key.casefold(): body.removeprefix('@@@LINK=')
                         for path in cls.link_files for key, body in auxiliary_records(path)}

    def test_global_redirect_constraints(self):
        validate_redirects(self.project, self.cards, self.link_files)

    def test_same_entry_reflines_are_sorted_ascending(self):
        for path in sorted((self.project / 'entries-jumps').glob('*.txt')):
            for key, body in auxiliary_records(path):
                reflines = [line for line in body.splitlines() if '<div class="refline">' in line]
                if len(reflines) > 1:
                    self.assertEqual(
                        reflines,
                        sort_same_entry_reflines(reflines),
                        f'{path.name}: {key!r} has out-of-order same-entry reflines',
                    )
        no_less = self.cards['no less']
        self.assertLess(no_less.index('less_1_s1"'), no_less.index('less_2_s3"'))
        no_matter = self.cards['no matter what']
        self.assertLess(no_matter.index('matter_1_s41"'), no_matter.index('matter_1_s43"'))

        merged_text = _merge_jump_files(self.project / 'entries-jumps').decode('utf-8')
        for record in merged_text.removesuffix('\n').removesuffix('\n</>').split('\n</>\n'):
            key, _, body = record.partition('\n')
            reflines = [line for line in body.splitlines() if '<div class="refline">' in line]
            if len(reflines) > 1:
                self.assertEqual(
                    reflines,
                    sort_same_entry_reflines(reflines),
                    f'merged {key!r} has out-of-order same-entry reflines',
                )

    def test_short_queries_preserve_abbreviations_and_required_words(self):
        for invalid, valid, anchor in (
            ('A level in', 'A/S level in', 'a_s_level_s1'),
            ('S level in', 'A/S level in', 'a_s_level_s1'),
            ('put behind', 'put behind you', 'put_s74'),
            ('the society at large', 'society at large', 'large_1_s6'),
        ):
            with self.subTest(query=invalid):
                self.assertNotIn(invalid.casefold(), self.redirects)
                self.assertNotIn(invalid.casefold(), self.cards)
                target = self.redirects.get(valid.casefold(), valid)
                self.assertIn(f'_{anchor}"', self.cards[target.casefold()])

    def test_reviewed_queries_keep_distinct_senses(self):
        for query, expected in (
            ('get a grip on', ['grip_1_s3']),
            ('get a grip on yourself', ['grip_1_s9']),
            ('there goes', ['there_2_s28']),
            ("for heaven's sake", ['heaven_s4']),
            ('hit rock bottom', ['rock_bottom_s2', 'hit_1_s9', 'bottom_1_s18']),
            ('throw off balance', ['balance_1_s6', 'off_balance_s3', 'off_balance_s1']),
        ):
            with self.subTest(query=query):
                target = self.redirects.get(query, query)
                bodies = [body for key, body in self.cards.items()
                          if lookup_key(key) == lookup_key(target)]
                anchors = re.findall(r'href="entry://[^"#]+#[0-9a-f]+_([^"]+)"', ''.join(bodies))
                self.assertCountEqual(anchors, expected)

    def test_reviewed_branches_resolve_to_the_matching_card(self):
        for query, card, anchor in (
            ('the hell to pay', 'the devil/hell to pay', 'pay_1_s22'),
            ('people say that', 'they say/people say/it is said that', 'say_1_s4'),
            ('be hedged in', 'hedge in', 'hedge_2_s7'),
        ):
            with self.subTest(query=query):
                self.assertEqual(self.redirects.get(query), card)
                self.assertIn(f'{anchor}"', self.cards[card])

    def test_query_branches_only_add_distinct_meanings(self):
        for query, kept, redundant in (
            ('fill up', 'fill_1_s38', 'fill_1_s42'),
            ('cut off', 'cut_1_s105', 'cut_1_s112'),
            ('set on', 'set_1_s80', 'set_1_s84'),
            ('score off', 'score_2_s11', 'score_2_s4'),
            ('ahead of schedule', 'ahead_s7', 'schedule_1_s1'),
            ('bear in mind that', 'bear_1_s5', 'mind_1_s9'),
            ('a bumpy ride', 'ride_2_s6', 'bumpy_s4'),
            ('off season', 'off_2_s4', 'season_1_s3'),
            ('broad spectrum', 'broad_1_s2', 'spectrum_s1'),
            ('get back', 'get_s94', 'back_1_s1'),
            ('go back', 'go_1_s119', 'back_1_s1'),
            ('leave behind', 'leave_1_s35', 'leave_1_s5'),
            ('head back', 'head_2_s1', 'back_1_s1'),
            ('take time off', 'take_1_s96', 'time_off_s1'),
            ('straight ahead', 'ahead_s1', 'straight_1_s1'),
        ):
            with self.subTest(query=query):
                body = self.cards[self.redirects.get(query, query).casefold()]
                self.assertIn(f'_{kept}"', body)
                self.assertNotIn(f'_{redundant}"', body)

    def test_nested_query_labels_resolve_under_the_required_expression(self):
        for short, full, anchor in (
            ('aim at', 'take aim at', 'aim_1_s3'),
            ('go for', 'go all out', 'go_1_s60'),
            ('run to', 'come running', 'run_1_s55'),
            ('set on', 'set straight/right', 'set_1_s25'),
            ('bother about', 'not bother/not bother your head', 'bother_1_s11'),
            ('bother with', 'not bother/not bother your head', 'bother_1_s11'),
            ('what to do with', 'what to do with yourself', 'do_2_s91'),
        ):
            with self.subTest(query=short):
                self.assertIn(f'_{anchor}"', self.cards[self.redirects.get(full, full)])
                self.assertNotIn(f'_{anchor}"', self.cards[self.redirects.get(short, short)])
        self.assertEqual(self.redirects.get('take a grip on yourself'), 'get/take a grip on')

    def test_reviewed_shared_queries_keep_old_and_new_senses(self):
        for query, expected in (
            ('admit to', {'admit_s1', 'admit_s2', 'admit_s3', 'admit_s4'}),
            ('climb down', {'climb_1_s1', 'climb_1_s13'}),
            ('know how', {'know_1_s1', 'know_1_s2', 'know_1_s4'}),
            ('prop up against', {'prop_1_s3'}),
            ('second hand', {'hand_1_s28', 'hand_1_s78'}),
        ):
            with self.subTest(query=query):
                self.assertIsNone(self.redirects.get(query))
                body = self.cards.get(query, '')
                anchors = re.findall(r'href="entry://[^"#]+#[0-9a-f]+_([^"]+)"', body)
                self.assertCountEqual(anchors, expected)
        self.assertIn('settle_s27"', self.cards['settle into'])
        self.assertNotIn('settle_s3"', self.cards['settle into'])

    def test_reviewed_cards_display_the_source_phrase_and_sense(self):
        beside = self.cards['fall into step beside']
        self.assertIn('fall_1_s36"', beside)
        self.assertIn('>fall into step beside/with</span>', beside)
        self.assertIn('>fall into step with</span>', self.cards['fall into step with'])
        self.assertIn('to start to walk next to someone else', beside)
        self.assertIn('other members of a group', self.cards['fall into step with'])
        self.assertRegex(self.cards['draw attention to'],
                         r'draw_1_s3"[^\n]*>draw attention to yourself</span>')
        commonwealth = self.cards['the commonwealth']
        self.assertRegex(commonwealth, r'entry://Commonwealth#[^"]+_commonwealth_s1"')
        self.assertRegex(commonwealth, r'entry://Commonwealth#[^"]+_commonwealth_s2"')
        for example in ('Virginia and Kentucky', 'Puerto Rico', 'Australia'):
            self.assertIn(example, commonwealth)

    def test_existing_aliases_keep_only_senses_supported_by_their_query(self):
        for query, shared, anchor, shared_only in (
            ('be the done thing', 'be done', 'done_2_s8', ('done_2_s12', 'done_2_s14')),
            ('book into', 'book in', 'book_2_s9', ('book_2_s5',)),
            ('cling on to', 'cling to', 'cling_s7', ('cling_s1', 'cling_s2')),
            ('roll round', 'roll around', 'roll_1_s40', ('roll_1_s6',)),
            ('skip out', 'skip off', 'skip_1_s16', ('skip_1_s12',)),
            ('step aside', 'step down', 'step_2_s10', ('step_2_s1',)),
        ):
            with self.subTest(query=query):
                self.assertIsNone(self.redirects.get(query))
                card = self.cards.get(query, '')
                self.assertEqual(card.count('<div class="refline">'), 1)
                self.assertIn(f'{anchor}"', card)
                for other in shared_only:
                    self.assertNotIn(f'{other}"', card)
                    self.assertIn(f'{other}"', self.cards[shared])

    def test_short_queries_keep_their_polarity_and_required_reflexive(self):
        for query, required, excluded in (
            ('good for', 'good_1_s6', 'good_2_s2'),
            ('seat beside', 'seat_2_s4', 'seat_2_s3'),
            ('seat in', 'seat_1_s2', 'seat_2_s3'),
            ('seat on', 'seat_1_s2', 'seat_2_s3'),
        ):
            with self.subTest(query=query):
                self.assertIn(f'{required}"', self.cards[query])
                self.assertNotIn(f'{excluded}"', self.cards[query])
        self.assertIn('good_2_s2"', self.cards['not any good for'])
        self.assertIn('seat_2_s3"', self.cards['seat yourself'])

    def test_short_queries_show_one_row_per_matching_sense(self):
        for query, expected in (
            ('move from', {'move_1_s2', 'move_1_s6', 'move_1_s9', 'move_2_s3'}),
            ('put first', {'first_2_s11'}),
            ('scrape against', {'scrape_1_s2', 'scrape_1_s3'}),
            ('scrape on', {'scrape_1_s2', 'scrape_1_s3'}),
        ):
            with self.subTest(query=query):
                anchors = re.findall(r'href="entry://[^"#]+#[0-9a-f]+_([^"]+)"', self.cards[query])
                self.assertCountEqual(anchors, expected)

    def test_query_rows_respect_the_full_source_construction(self):
        for query, kept, excluded, full_query in (
            ('such as', 'such_s3', 'such_s7', 'such as/who/that'),
            ('way out', 'way_1_s1', 'way_1_s12', 'on the/your/its way'),
            ('have on', 'have_2_s66', 'have_2_s4', 'have on you'),
            ('thank for', 'thank_s1', 'thank_s3', 'thank heavens for'),
            ('stand on', 'stand_1_s4', 'stand_1_s37', 'stand firm on'),
            ('stand on', 'stand_1_s4', 'stand_1_s39', 'stand pat on'),
            ('poke in', 'poke_1_s2', 'poke_1_s5', 'poke a hole'),
            ('poke into', 'poke_1_s24', 'poke_1_s5', 'poke a hole'),
            ('poke through', 'poke_1_s3', 'poke_1_s5', 'poke a hole'),
            ('prop up against', 'prop_1_s3', 'prop_1_s6', 'prop up on/against/with'),
            ('sail for', 'sail_1_s2', 'sail_2_s3', 'set sail'),
            ('long since', 'since_s6', 'long_2_s3', 'long ago/since'),
        ):
            with self.subTest(query=query, excluded=excluded):
                self.assertIn(f'{kept}"', self.cards[query])
                self.assertNotIn(f'{excluded}"', self.cards[query])
                target = self.redirects.get(full_query, full_query).casefold()
                self.assertIn(f'{excluded}"', self.cards[target])

    def test_self_respecting_queries_keep_the_required_noun_slot(self):
        for query in ('any self-respecting would do', 'no self-respecting would do'):
            with self.subTest(query=query):
                self.assertIsNone(self.redirects.get(query))
                self.assertIsNone(self.cards.get(query))
        self.assertIn('self_respecting_s1"', self.cards['no/any self-respecting would do'])

    def test_single_sense_short_queries_use_the_matching_source_card(self):
        for query, target, anchor in (
            ('bargaining power', 'bargaining position/power', 'bargaining_s3'),
            ('were to do', 'was/were to do', 'be_1_s8'),
            ('long ago', 'long ago/a long time ago', 'ago_s1'),
            ('in the small hours', 'in the early/small hours of the morning', 'hour_s6'),
            ('star opposite', 'play/star/appear opposite', 'opposite_1_s3'),
            ('visible to the naked eye', 'visible to/with the naked eye', 'naked_s3'),
        ):
            with self.subTest(query=query):
                self.assertEqual(self.redirects.get(query), target)
                self.assertIsNone(self.cards.get(query))
                body = self.cards[target]
                self.assertEqual(body.count('<div class="refline">'), 1)
                self.assertIn(f'{anchor}"', body)

    def test_full_and_abbreviated_placeholder_queries_reach_the_same_senses(self):
        full_to_short = {'somebody': 'sb', 'something': 'sth'}
        short_to_full = {'sb': 'somebody', 'sth': 'something'}
        # Treat the possessive suffix as part of the lookup, and protect hyphenated words.
        placeholder = re.compile(r'(?<![\w-])(somebody|something|sb|sth)(?![\w-])')
        anchors_by_card = {
            key: set(re.findall(r'href="entry://([^\"]+)"', body))
            for key, body in self.cards.items()
        }
        anchors_by_lookup = defaultdict(set)
        keys = self.cards.keys() | self.redirects.keys()
        for key in keys:
            target = self.redirects.get(key, key).casefold()
            anchors_by_lookup[lookup_key(key)].update(anchors_by_card.get(target, {target}))

        families = {
            placeholder.sub(lambda match: short_to_full.get(match[0], match[0]), key)
            for key in keys if placeholder.search(key)
        }
        for full in sorted(families):
            short = placeholder.sub(lambda match: full_to_short[match[0]], full)
            with self.subTest(full=full, short=short):
                self.assertTrue(anchors_by_lookup[lookup_key(full)])
                self.assertEqual(anchors_by_lookup[lookup_key(full)], anchors_by_lookup[lookup_key(short)])

    def test_slot_queries_preserve_legacy_lookups_and_matching_senses(self):
        for query, expected in (
            ('wait for to do', ('wait_1_s1', 'wait_1_s2')),
            ('wait for somebody to do', ('wait_1_s1', 'wait_1_s2')),
            ('wait for something to do', ('wait_1_s1', 'wait_1_s2')),
            ('for something to do', ('for_1_s19',)),
            ("I'd hate for something to do", ('hate_1_s4',)),
            ('arrange for somebody to do', ('arrange_s2',)),
            ('it is rare to do', ('rare_s1',)),
            ('it is rare for to do', ('rare_s1',)),
            ('transmit to', ('transmit_s2',)),
            ('transmit from to', ('transmit_s2',)),
            ('range from something to', ('range_2_s1',)),
            ('sign for somebody to do', ('sign_1_s3', 'sign_2_s11')),
            ('did use to do', ('used_to_s1',)),
            ('did somebody use to do', ('used_to_s1', 'used_to_s2')),
            ('did sb use to do', ('used_to_s1', 'used_to_s2')),
            ('did something use to do', ('used_to_s2',)),
            ('did sth use to do', ('used_to_s2',)),
            ('did somebody use to be', ('used_to_s2',)),
            ('did something use to be', ('used_to_s2',)),
        ):
            with self.subTest(query=query):
                folded = query.casefold()
                target = self.redirects.get(folded, folded).casefold()
                anchors = set(re.findall(r'href="entry://[^"#]+#[0-9a-f]+_([^"]+)"',
                                         self.cards.get(target, '')))
                self.assertEqual(anchors, set(expected))

    def test_placeholder_review_keeps_required_reflexives_without_added_complements(self):
        for original, expanded in (
            ('congratulate yourself', 'congratulate yourself on'),
            ('cover yourself', 'cover yourself against'),
            ('discipline yourself', 'discipline yourself to do'),
            ('disentangle yourself', 'disentangle yourself from'),
            ('distance yourself', 'distance yourself from'),
            ('fancy yourself something', 'fancy yourself as'),
            ('help yourself', 'help yourself to'),
            ('ingratiate yourself', 'ingratiate yourself with'),
            ('unburden yourself', 'unburden yourself to'),
        ):
            with self.subTest(query=original):
                self.assertIn(original, self.cards)
                self.assertNotIn(expanded, self.cards)
                self.assertNotIn(expanded, self.redirects)

    def test_understanding_of_keeps_knowledge_and_interpretation_senses(self):
        for query, anchors in (
            ('understanding of', ('understanding_1_s1', 'understanding_1_s5')),
            ("somebody's understanding", ('understanding_1_s5',)),
        ):
            with self.subTest(query=query):
                for anchor in anchors:
                    self.assertIn(f'{anchor}"', self.cards[query])

    def test_reviewed_slash_branches_keep_exact_redirects(self):
        for query in ("if I'm dead", "if you're dead", "you're dead"):
            with self.subTest(query=query):
                self.assertEqual(self.redirects.get(query.casefold()),
                                 "if I'm dead/you're dead")
        self.assertIn('dead_1_s16"', self.cards["if i'm dead/you're dead"])
        self.assertEqual(self.redirects.get('out of force of habit'),
                         'by/through/out of force of habit')
        self.assertIn('force_1_s18"', self.cards['by/through/out of force of habit'])

    def test_complete_lexical_unit_branches_keep_exact_lookups(self):
        for anchors, queries in (
            (('reason_1_s4',), ('all the more reason why',)),
            (('associate_1_s3',), ('be associated',)),
            (('variance_s2',), ('be at variance',)),
            (('besotted_s2',), ('be besotted',)),
            (('right_2_s15',), ('be right up there',)),
            (('through_2_s2',), ('be through',)),
            (('carry_1_s32',), ('carry the can',)),
            (('fight_1_s11',), ('fight your way',)),
            (('find_1_s25',), ('find favour',)),
            (('mat_1_s5',), ('go to the mat',)),
            (('issue_1_s8',), ('have issues',)),
            (('high_2_s6',), ('high and dry',)),
            (('wish_1_s16',), ("I don't wish to interfere",)),
            (('alliance_s4',), ('in alliance',)),
            (('justification_s3',), ('in justification',)),
            (('sync_1_s2',), ('in sync',)),
            (('tune_1_s7',), ('in tune with', 'out of tune with')),
            (('pace_1_s5',), ('keep pace',)),
            (('askance_s2',), ('look askance',)),
            (('lose_s14',), ('lose touch',)),
            (('way_1_s8',), ('make way',)),
            (('league_s4',), ('not be in the same league',)),
            (('fig_s3',), ('not care a fig',)),
            (('bean_1_s9',), ('not care beans', 'not know beans')),
            (('half_3_s8',), ('not half as good', 'not half as interesting',
                              'not half so good', 'not half so interesting')),
            (('alert_3_s3',), ('on alert for', 'on the alert')),
            (('loan_1_s4',), ('on loan',)),
            (('sync_1_s4',), ('out of sync',)),
            (('pay_1_s5',), ('pay attention',)),
            (('guard_1_s2', 'stand_1_s56'), ('stand guard',)),
            (('street_1_s9',), ('streets ahead',)),
            (('place_1_s24',), ('take second place',)),
            (('piss_2_s4',), ('take the piss',)),
            (('cudgel_s3',), ('take up the cudgels',)),
            (('dope_1_s6',), ('the dope',)),
            (('exact_1_s7',), ('the exact opposite',)),
            (('lowdown_s2',), ('the lowdown',)),
            (('turn_1_s8',), ('turn your back',)),
        ):
            for query in queries:
                with self.subTest(query=query):
                    key = query.casefold()
                    target = self.redirects.get(key, key).casefold()
                    body = self.cards.get(target)
                    self.assertIsNotNone(body, f'Missing jump card for {target!r}')
                    for anchor in anchors:
                        self.assertIn(f'{anchor}"', body)

    def test_strict_review_corrections_keep_supported_query_paths(self):
        for query, anchor in {
            'a little goes a long way': 'little_2_s9',
            'be answerable to': 'answerable_s2',
            'be at variance': 'variance_s2',
            'be at variance with': 'variance_s2',
            'be besotted': 'besotted_s2',
            'be besotted with': 'besotted_s2',
            'be right up there': 'right_2_s15',
            'be right up there with': 'right_2_s15',
            'draw a cheque': 'draw_1_s34',
            'draw a cheque on': 'draw_1_s34',
            'draw a check on': 'draw_1_s34',
            'fill up': 'fill_1_s10',
            'under the weight of': 'weight_1_s3',
            'shed light on': 'light_1_s17',
            'take on': 'take_2_s3',
            'wander through': 'wander_1_s8',
            'war against': 'war_s2',
        }.items():
            with self.subTest(query=query):
                target = self.redirects.get(query, query).casefold()
                self.assertIn(f'{anchor}"', self.cards.get(target, ''))

        self.assertNotIn('be answerable to', self.redirects)
        self.assertNotIn('be answerable to for', self.cards)

        play = self.cards['play about']
        self.assertIn('play_2_s1"', play)
        self.assertIn('play_1_s58"', play)
        self.assertIn('<span class="lexvar"> play about</span>', play)

        shed = self.cards['shed light on']
        self.assertIn('shed_2_s3"', shed)
        self.assertIn('to make something easier to understand', shed)
        self.assertNotIn('it lights the area around it', shed)

    def test_strict_review_corrections_exclude_other_senses(self):
        for query, expected, unrelated in (
            ('the new year', 'new_year_s3', 'new_year_s1'),
            ('vanish from', 'vanish_s2', 'vanish_s1'),
            ('weight of', 'weight_1_s5', 'weight_1_s1'),
            ('make a call', 'call_2_s5', 'call_2_s1'),
            ('pose a challenge', 'challenge_1_s2', 'challenge_1_s1'),
            ('pose a challenge to', 'challenge_1_s2', 'challenge_1_s1'),
            ('present a challenge', 'challenge_1_s2', 'challenge_1_s1'),
            ('present a challenge to', 'challenge_1_s2', 'challenge_1_s1'),
            ('wander in', 'wander_1_s1', 'wander_1_s8'),
            ('wander around', 'wander_1_s1', 'wander_1_s8'),
            ('war between', 'war_s1', 'war_s2'),
            ('war with', 'war_s1', 'war_s2'),
        ):
            with self.subTest(query=query):
                target = self.redirects.get(query, query).casefold()
                body = self.cards.get(target, '')
                self.assertIn(f'{expected}"', body)
                self.assertNotIn(f'{unrelated}"', body)

        self.assertNotIn('weight_1_s3"', self.cards['weight of'])

        express = self.cards['express in']
        self.assertIn('express_1_s1"', express)
        self.assertIn('express_1_s5"', express)
        self.assertIn('<span class="propform">express something in/by/through something</span>', express)
        self.assertNotIn('express doubts/reservations', express)

    def test_auxiliary_headwords_have_no_parentheses(self):
        self.assertEqual(
            sorted(key for key in self.cards.keys() | self.redirects.keys() if '(' in key or ')' in key),
            [],
        )

    def test_removed_parentheses_keep_lookup_paths(self):
        card = self.cards['at full tilt']
        self.assertIn('full_1_s31"', card)
        self.assertIn('tilt_2_s2"', card)
        self.assertEqual(self.redirects.get('on the radar'), 'on the radar screen')
        self.assertIn('radar_s3"', self.cards['on the radar screen'])

    def test_optional_word_omissions_keep_matching_references(self):
        for query, anchors in {
            'at the top': ('at_s1',),
            'cast a glance': ('cast_1_s8', 'glance_2_s1'),
            'go back to': ('go_1_s122', 'back_1_s2'),
            'in stable condition': ('stable_1_s1', 'condition_1_s8'),
            'last post': ('post_1_s5',),
            'set against': ('set_1_s38', 'set_3_s6'),
            'tighten your grip': ('tighten_s5', 'grip_1_s2'),
            'within sight': ('sight_1_s6', 'within_s2'),
        }.items():
            with self.subTest(query=query):
                self.assertIsNone(self.redirects.get(query))
                for anchor in anchors:
                    self.assertIn(f'{anchor}"', self.cards.get(query, ''))
        self.assertNotIn('heap_1_s8"', self.cards.get('at the top', ''))
        self.assertIn('way_1_s22"', self.cards[self.redirects['clear the way'].casefold()])

    def test_shared_optional_queries_keep_all_matching_sources(self):
        for query, anchors in {
            'all day': {'all__s3', 'day_s3'},
            'come naturally': {'come_1_s30', 'naturally_s3'},
            'hold responsible': {'hold_1_s10', 'responsible_s1'},
        }.items():
            with self.subTest(query=query):
                card = self.cards.get(query, '')
                self.assertEqual(card.count('<div class="refline">'), len(anchors))
                for anchor in anchors:
                    self.assertIn(f'{anchor}"', card)
                self.assertIsNone(self.redirects.get(query))
        self.assertIn('long_2_s17"', self.cards['all day long'])

    def test_hyphenated_all_day_has_an_exact_adjective_card(self):
        adjective = self.cards.get('all-day', '')
        self.assertEqual(adjective.count('<div class="refline">'), 1)
        self.assertIn('all__s3"', adjective)
        self.assertIn('continuing for the whole day or night', adjective)
        self.assertIn('day_s3"', self.cards['all day'])
        self.assertEqual(self.redirects.get('all-night'), 'all-day/all-night')
        self.assertIn('all__s3"', self.cards['all-day/all-night'])

    def test_optional_queries_resolve_across_features(self):
        for query, anchors in {
            'shoot a glance': ('shoot_1_s7', 'glance_2_s1'),
            'throw a glance': ('throw_1_s20', 'glance_2_s1'),
            'you know what': ('know_1_s30', 'know_1_s70'),
            'make a call': ('call_2_s5', 'call_2_s7'),
            'second hand': ('hand_1_s28',),
            'by comparison': ('comparison_s1',),
            'in dirt': ('dirt_s2',),
        }.items():
            with self.subTest(query=query):
                self.assertIsNone(self.redirects.get(query))
                body = self.cards.get(query, '')
                for anchor in anchors:
                    self.assertIn(f'{anchor}"', body)
        self.assertNotIn('pale_2_s5"', self.cards.get('by comparison', ''))
        self.assertNotIn('rub_1_s14"', self.cards.get('in dirt', ''))
        self.assertIn('pale_2_s5"', self.cards['pale in/by comparison'])
        self.assertEqual(self.redirects.get('all sorts'), 'all sorts of')
        self.assertIn('sort_1_s1"', self.cards['all sorts of'])

    def test_slash_phrases_keep_their_complements(self):
        for key in ('ahead behind the curve', 'ahead behind time'):
            self.assertNotIn(key, self.redirects)
            self.assertNotIn(key, self.cards)
        self.assertIn('entry://curve#', self.cards['ahead of the curve'])
        self.assertIn('entry://ahead#', self.cards['ahead of'])
        self.assertNotIn('entry://curve#', self.cards['ahead of'])

    def test_shared_alias_has_both_sources_without_polluting_other_queries(self):
        self.assertIn('shoot_1_s48', self.cards['shoot at'])
        self.assertIn('shoot_1_s2"', self.cards['shoot at'])
        self.assertNotIn('shoot_1_s2"', self.cards['shoot for/at'])
        self.assertIn('close_2_s4', self.cards['close to'])
        self.assertNotIn('close_2_s4', self.cards['close up/up close/close to'])

    def test_reviewed_alias_keeps_both_amount_senses(self):
        self.assertIsNone(self.redirects.get('a little more'))
        card = self.cards['a little more']
        self.assertIn('little_3_s2"', card)
        self.assertIn('more_2_s2"', card)
        self.assertNotIn('more_2_s2"', self.cards['a little more/better/further'])

    def test_carbonise_uses_the_full_british_spelling(self):
        self.assertEqual(self.redirects.get('carbonise'), 'carbonize')
        self.assertNotIn('ise', self.redirects)
        self.assertNotIn('ise', self.cards)

    def test_have_to_reaches_the_modal_entry(self):
        anchor = '6504937708254a64972bf4d4ccdfcc9d_LDOCE6_have_3'
        modal = f'entry://have#{anchor}"'
        self.assertIsNone(self.redirects.get('have to'))
        self.assertEqual(self.redirects.get('have got to'), 'have to')
        self.assertEqual(self.redirects.get('have got to do'), 'have to')
        self.assertIn(modal, self.cards.get('have to', ''))
        self.assertIn(modal, self.cards.get('have to do', ''))
        self.assertIn('have_2_s20"', self.cards['have to do'])
        self.assertNotIn('yourself_s8"', self.cards.get('have to', ''))

        [have] = source_for(self.project).bodies('have')
        _, marker, modal_entry = have.partition(f'<a name="{anchor}"></a>')
        self.assertTrue(marker)
        self.assertIn('class="lexvar">have to do something</span>', modal_entry)
        self.assertIn('class="lexvar"> have got to do something</span>', modal_entry)
        self.assertIn('you must do it because it is necessary', modal_entry)

        self.assertEqual(self.redirects.get('have to yourself'), 'have all to yourself')
        reflexive = self.cards.get('have all to yourself', '')
        self.assertIn('yourself_s8"', reflexive)
        self.assertIn('have_2_s37"', reflexive)
        self.assertEqual(self.redirects.get('have got to yourself'), 'have got all to yourself')

    def test_power_and_leave_queries_preserve_required_people(self):
        self.assertNotIn('be in power', self.redirects)
        self.assertIn('power_1_s2"', self.cards['in power'])
        self.assertEqual(
            set(re.findall(r'href="entry://power#[0-9a-f]+_([^"]+)"', self.cards['be in power'])),
            {'power_1_s2', 'power_1_s15', 'power_1_s19'},
        )
        personal = self.cards.get("be in somebody's power", '')
        self.assertIn('power_1_s19"', personal)
        self.assertIn('power_1_s15"', personal)
        self.assertIn('power_1_s15"', self.cards[self.redirects["be within somebody's power"].casefold()])

        for key in ('leave it to to do', 'leave it up to to do', 'leave it to'):
            self.assertNotIn(key, self.cards)
            self.assertIsNone(self.redirects.get(key))
        short = self.cards.get('leave it to somebody', '')
        full = self.cards.get('leave it to somebody to do', '')
        for body in (short, full):
            self.assertIn('leave_1_s12"', body)
            self.assertIn('leave_1_s30"', body)
        self.assertIn('leave_1_s12"', self.cards['leave it up to somebody to do'])
        self.assertEqual(self.redirects.get('leave it to sb'), 'leave it to somebody')

    def test_variant_collisions_preserve_unrelated_targets(self):
        self.assertNotIn('a-z', self.redirects)
        self.assertIn('entry://A to Z', self.cards['a-z'])
        self.assertNotIn('-log', self.redirects)
        self.assertIn('entry://-logue', self.cards['-log'])

    def test_recipient_queries_reach_their_own_senses(self):
        for key, anchors in {
            'owe it to somebody to do': ('owe_s8',),
            'owe it to yourself to do': ('owe_s10',),
            'appeal to somebody to do': ('appeal_1_s1', 'appeal_2_s1'),
            'beckon to somebody to do': ('beckon_s1',),
            'it occurs to somebody to do': ('occur_s4',),
            'look to somebody to do': ('look_1_s101',),
            'motion to somebody to do': ('motion_2_s1',),
            'sign to somebody to do': ('sign_2_s11',),
            'signal to somebody to do': ('signal_2_s1',),
            'signal to do': ('signal_1_s1', 'signal_2_s1'),
        }.items():
            with self.subTest(key=key):
                body = self.cards.get(key, '')
                self.assertEqual(body.count('<div class="refline">'), len(anchors))
                for anchor in anchors:
                    self.assertIn(f'{anchor}"', body)

        for verb in ('beckon', 'signal'):
            key = f'{verb} to somebody to do'
            self.assertEqual(self.redirects.get(f'{verb} somebody to do'), key)
            self.assertEqual(self.redirects.get(f'{verb} to sb to do'), key)
        self.assertNotIn('beckon to do', self.redirects)
        present = self.cards.keys() | self.redirects.keys()
        self.assertFalse(any(' to to do' in key for key in present))

    def test_reviewed_slash_branches_reach_the_expected_senses(self):
        for key, anchor in {
            'all eyes are on': 'eye_1_s66', 'all eyes are watching': 'eye_1_s66',
            'calculate how much': 'calculate_s1', 'calculate how many': 'calculate_s1',
            'all-inclusive': 'inclusive_s1', 'battery-powered': 'powered_s1',
            'nuclear-powered': 'powered_s1', 'ex-wife': 'wife_s1',
            'half-full': 'full_1_s1', 'well-ventilated': 'ventilate_s1',
            'sorry': 'sorry_s2', "that's tough": 'tough_1_s7', 'yours truly': 'yours_s7',
        }.items():
            with self.subTest(key=key):
                target = self.redirects.get(key, key).casefold()
                self.assertIn(f'{anchor}"', self.cards.get(target, ''))
        for alias in (
            'all eyes are on on', 'all eyes are watching on', 'calculate how how many',
            'calculate how much many', 'all-inclusive inclusive', 'battery-powered powered',
            'nuclear-powered powered', 'ex-wife wife', 'half-full full',
            'well-ventilated ventilated', 'sorry sorry', 'tough tough', 'yours yours',
        ):
            with self.subTest(alias=alias):
                self.assertNotIn(alias, self.redirects)

    def test_audited_queries_reach_every_matching_sense(self):
        for query, anchors in {
            'for fear': ('fear_1_s3',),
            'glance at': ('glance_1_s1', 'glance_1_s2'),
            'retreat into': ('retreat_1_s2', 'retreat_1_s4', 'retreat_1_s6'),
            'be in power to do': ('power_1_s15',),
            'be in/within power to do': ('power_1_s15',),
            'be within power': ('power_1_s15',),
            'be within power to do': ('power_1_s15',),
            'happens to': ('happen_s3',),
            'is wrong': ('wrong_1_s4',),
            'leave to be desired': ('leave_1_s21',),
            'have something to say': ('say_1_s1',),
            'have sth to say': ('say_1_s1',),
            'have to say': ('say_1_s1',),
            'bound up': ('bound_3_s1',),
            'football boots': ('football_s1',),
            'right there': ('right_2_s1',),
            'tv station': ('tv_s1',),
            'next year': ('next_1_s1', 'year_s2'),
            'the next day': ('next_1_s1',),
            'something special': ('special_1_s1',),
            'something suspicious': ('suspicious_s2',),
            'something happens': ('happen_s1',),
            'something happens to': ('happen_s3',),
            'say something about': ('say_1_s1',),
            "something's the matter": ('matter_1_s9',),
            'leave something to be desired': ('leave_1_s21',),
            'find it in yourself to do': ('find_1_s21',),
            'find it in your heart to do': ('find_1_s21',),
            '5%': ('percent_1_s2', 'percent_2_s2'),
            '10%': ('percent_1_s2', 'percent_2_s2'),
            '5 percent': ('percent_1_s2', 'percent_2_s2'),
            '10 percent': ('percent_1_s2', 'percent_2_s2'),
            'come under attack': ('come_1_s254', 'attack_1_s2', 'attack_1_s3'),
            'one day': ('one_3_s3', 'day_s7'),
            'above freezing': ('freezing_2_s2', 'above_1_s2'),
            'retreat to': ('retreat_1_s2', 'retreat_1_s4'),
            'on an equal footing': ('equal_1_s6', 'footing_s1'),
            'know nothing about': ('know_1_s1',),
            'know nothing of': ('know_1_s1',),
            'insofar as': ('far_1_s38',),
            'in so far as': ('far_1_s38',),
        }.items():
            with self.subTest(query=query):
                target = self.redirects.get(query, query).casefold()
                body = self.cards.get(target, '')
                for anchor in anchors:
                    self.assertIn(f'{anchor}"', body)

        for invalid in ('5 percent 5%', '5 percent /10 percent', 'the matter', 'leave a lot'):
            self.assertNotIn(invalid, self.redirects)

    def test_shared_queries_keep_distinct_senses(self):
        for query, anchors in {
            # sight_1_s24 moved to 'be sick of the sight of' (the sight of
            # is not omissible); see test below.
            'be sick of': ('sick_1_s11',),
            'be sick of the sight of': ('sight_1_s24',),
            'burrow into': ('burrow_1_s1', 'burrow_1_s2', 'burrow_1_s3'),
            'climb up': ('climb_1_s1', 'climb_1_s4'),
            'creep into': ('creep_1_s1', 'creep_1_s3', 'creep_1_s5'),
            'explain how': ('explain_s1', 'explain_s2'),
            'explain what': ('explain_s1', 'explain_s2'),
            'explain why': ('explain_s1', 'explain_s2'),
            'fight over': ('fight_1_s1', 'fight_1_s2', 'fight_1_s6', 'fight_2_s1', 'fight_2_s3'),
            'gnaw at': ('gnaw_s1', 'gnaw_s3'),
            'peep into': ('peep_1_s1', 'peep_2_s1'),
            'play a part': ('part_1_s6', 'play_1_s5', 'play_1_s7'),
            'play a role': ('play_1_s5', 'play_1_s7'),
            'shine in': ('shine_1_s1', 'shine_1_s6'),
            'stream out': ('stream_2_s1', 'stream_2_s2', 'stream_2_s5'),
        }.items():
            with self.subTest(query=query):
                body = self.cards.get(self.redirects.get(query, query).casefold(), '')
                for anchor in anchors:
                    self.assertIn(f'{anchor}"', body)

    def test_short_queries_keep_senses_with_omissible_words(self):
        for query, anchors in {
            'a judgment': ('judgment_s1', 'judgment_s5'),
            'a load': ('load_1_s1', 'load_1_s3'),
            'a pig': ('pig_1_s1', 'pig_1_s5'),
            'at the periphery': ('periphery_s1', 'periphery_s3'),
            'keep in touch': ('touch_2_s4', 'touch_2_s6'),
            'keep quiet': ('keep_1_s34', 'keep_1_s12'),
            'my word': ('word_1_s30', 'word_1_s59'),
            'on the periphery': ('periphery_s1', 'periphery_s3'),
            'put the clock back': ('clock_1_s5', 'clock_1_s7'),
            'smitten by': ('smitten_2_s1', 'smitten_2_s3'),
            'smitten with': ('smitten_2_s1', 'smitten_2_s3'),
            'spill into': ('spill_1_s2', 'spill_1_s10'),
            'spill onto': ('spill_1_s2', 'spill_1_s10'),
            'stay in touch': ('touch_2_s4', 'touch_2_s6'),
            'the bill': ('bill_1_s1', 'bill_1_s14'),
            'the business': ('business_s2', 'business_s35'),
            'the field': ('field_1_s1', 'field_1_s11'),
        }.items():
            with self.subTest(query=query):
                body = self.cards.get(self.redirects.get(query, query).casefold(), '')
                for anchor in anchors:
                    self.assertIn(f'{anchor}"', body)
        self.assertNotIn('keep quiet/keep quiet', self.cards.keys() | self.redirects.keys())

    def test_short_queries_exclude_senses_that_require_other_words(self):
        for query, (anchor, wrong) in {
            'be strung along/across': ('string_2_s4', 'string_2_s7'),
            'concern about': ('concern_1_s1', 'concern_2_s5'),
            'concern with': ('concern_1_s1', 'concern_2_s5'),
            'drenched in': ('drenched_s1', 'drenched_s3'),
            'gaze at': ('gaze_1_s1', 'navel_s3'),
            'in years': ('year_s4', 'come_1_s24'),
            'rap on': ('rap_2_s1', 'rap_2_s6'),
            'relation to': ('relation_s6', 'bear_1_s10'),
            'to one side': ('side_1_s1', 'leave_1_s24'),
        }.items():
            with self.subTest(query=query):
                body = self.cards.get(self.redirects.get(query, query).casefold(), '')
                self.assertIn(f'{anchor}"', body)
                self.assertNotIn(f'{wrong}"', body)

    def test_shorthand_and_correctly_punctuated_queries(self):
        for query, anchor in {
            'the others': 'other_s2',
            'have sth to say': 'say_1_s1',
            'know sth about': 'know_1_s1',
            'know sth of': 'know_1_s1',
            'say sth about': 'say_1_s1',
            'sth happens': 'happen_s1',
            'sth happens to': 'happen_s3',
            'sth special': 'special_1_s1',
            'sth suspicious': 'suspicious_s2',
            "sth's the matter": 'matter_1_s9',
            'there is sth sinister about': 'sinister_s1',
            'if the cap fits, wear it': 'fit_1_s11',
            'when in rome, do as the romans do': 'rome_s5',
            "i don't want to sound, but": 'want_1_s16',
            'explain to sb why': 'explain_s1',
        }.items():
            with self.subTest(query=query):
                target = self.redirects.get(query, query).casefold()
                self.assertIn(f'{anchor}"', self.cards.get(target, ''))
        self.assertFalse(any(' ,' in k for k in self.cards.keys() | self.redirects.keys()))

    def test_truncated_redirects_do_not_own_queries(self):
        for query in (
            '20 minutes', 'at a', 'at weekly', 'better than', 'cut it', 'give the',
            'go right', 'have the', 'in good', 'in its', 'keep your', 'make a',
            'minute now', 'not too', 'on radar', 'or death', 'put a', "there's a",
            'will do', 'you are', 'explain to how', 'explain to what', 'explain to why',
        ):
            with self.subTest(query=query):
                self.assertNotIn(query, self.redirects)
        for query in ('all of 20 minutes', 'cut it out', 'on the radar', 'at a stroke'):
            with self.subTest(query=query):
                self.assertIn(query, self.cards.keys() | self.redirects.keys())

    def test_reviewed_repair_divergence_is_pinned(self):
        # The strict-features action batch (2026-12-12) intentionally
        # diverges from repair_slash_aliases: it deleted malformed/clipped
        # aliases (that's just the way goes/is, stick from), kept the
        # reviewed single-row collision cards. Pin the remaining known
        # divergence (file, alias, target) as multisets
        # pending a features.txt ruling; any *new* repair change, or
        # drift inside the known divergence, still fails this test.
        from collections import Counter
        _, report = plan(self.project)
        self.assertEqual(
            sorted(Path(p).name for p in report['changed_files']),
            ['collocation_links.txt', 'lexical_unit_links.txt',
             'lookup_collisions.txt', 'prep_collocation_links.txt'])
        self.assertEqual(
            Counter((x['file'], x['alias'], x['target'])
                    for x in report['added']),
            Counter({
                ('lexical_unit_links.txt', "that's just the way goes",
                 "that's just the way is/that's just the way goes"): 1,
                ('lexical_unit_links.txt', "that's just the way is",
                 "that's just the way is/that's just the way goes"): 1,
                ('lexical_unit_links.txt', "that's the way goes",
                 "that's just the way is/that's just the way goes"): 1,
                ('lexical_unit_links.txt', "that's the way is",
                 "that's just the way is/that's just the way goes"): 1,
                ('prep_collocation_links.txt', 'stick from',
                 'stick out from'): 1,
            }))
        self.assertEqual(
            Counter((x['file'], x['alias'], x['target'])
                    for x in report['removed']),
            Counter({('collocation_links.txt', "you're dead",
                      "if I'm dead/you're dead"): 1}))
        self.assertEqual(
            Counter((x['file'], x['alias'], x['target'])
                    for x in report['merged']),
            Counter({
                ('lookup_collisions.txt', 'look out for',
                 'look out for number one'): 1,
                ('lookup_collisions.txt', 'back into',
                 'back into/towards/out of'): 1,
                ('lookup_collisions.txt', 'finish off',
                 'finish off/finish off by doing'): 1,
                ('lookup_collisions.txt', 'reverse into',
                 'reverse into/out of'): 1,
                ('lookup_collisions.txt', 'reverse out of',
                 'reverse into/out of'): 1,
            }))
        self.assertEqual(report['moved'], [])
        self.assertNotIn('talk to face to face', self.redirects)
        self.assertNotIn('talk to face to face', self.cards)

    def test_no_space_around_slash_in_auxiliary_keys(self):
        bad = [
            (path.name, key)
            for path in (*sorted((self.project / 'entries-jumps').glob('*.txt')), *self.link_files)
            for key, _ in auxiliary_records(path)
            if ' /' in key or '/ ' in key
        ]
        self.assertEqual(bad, [])

    def test_no_casefold_duplicate_keys_within_jump_files(self):
        dups = []
        for path in sorted((self.project / 'entries-jumps').glob('*.txt')):
            seen = set()
            for key, _ in auxiliary_records(path):
                folded = key.casefold()
                if folded in seen:
                    dups.append((path.name, key))
                seen.add(folded)
        self.assertEqual(dups, [])

    def test_bumpy_ride_and_bad_time_queries_include_all_matching_senses(self):
        for query, anchors in {
            'a bumpy ride': ('ride_2_s6', 'ride_2_s1'),
            'a bad time': ('bad_1_s8', 'time_1_s4'),
        }.items():
            with self.subTest(query=query):
                resolved = self.redirects.get(query, query).casefold()
                body = self.cards.get(resolved, '')
                for anchor in anchors:
                    self.assertIn(f'{anchor}"', body)

        self.assertIsNone(self.redirects.get('a bad time'))
        self.assertIn('ride_2_s1"', self.cards['a smooth/comfortable/bumpy ride'])
        self.assertIn('bad_1_s8"', self.cards['a bad time/moment'])
        self.assertIn('time_1_s4"', self.cards['a good/bad time'])
        self.assertEqual(self.redirects.get('a bad moment'), 'a bad time/moment')
        self.assertEqual(self.redirects.get('a good time'), 'a good/bad time')

    def test_be_bound_excludes_bound_together_by(self):
        self.assertIsNone(self.redirects.get('be bound'))
        be_bound = self.cards.get('be bound', '')
        self.assertIn('bound_2_s4"', be_bound)
        self.assertIn('bind_1_s3"', be_bound)
        self.assertNotIn('bound_2_s10"', be_bound)

        be_bound_by = self.cards.get('be bound by', '')
        for anchor in ('bound_2_s4', 'bind_1_s3', 'bound_2_s10'):
            self.assertIn(f'{anchor}"', be_bound_by)

    def test_propforms_keep_required_subject_and_object_slots(self):
        import generate_lexical_units as glu

        self.assertEqual(glu.normalize_without_placeholders('call for somebody to do something'),
                         'call for somebody to do')
        self.assertEqual(glu.to_canonical_key('call for somebody to do something'),
                         'call for somebody to do')
        self.assertEqual(glu.normalize_without_placeholders("it's time somebody did something"),
                         "it's time somebody did")
        self.assertEqual(glu.to_canonical_key("it's time somebody did something"),
                         "it's time somebody did")

        self.assertNotIn('call for to do', self.cards)
        self.assertNotIn('call for to do', self.redirects)
        self.assertNotIn("it's time did", self.cards)
        self.assertNotIn("it's time did", self.redirects)

        for query in ('call for somebody to do', 'call for sb to do', 'call for somebody to do something'):
            with self.subTest(query=query):
                resolved = self.redirects.get(query, query).casefold()
                self.assertIn('call_2_s6"', self.cards.get(resolved, ''))
        for query in ("it's time somebody did", "it's time sb did", "it's time somebody did something"):
            with self.subTest(query=query):
                resolved = self.redirects.get(query, query).casefold()
                self.assertIn('time_1_s4"', self.cards.get(resolved, ''))

        self.assertIn('call_1_s51"', self.cards.get('call for', ''))
        self.assertIn('call_2_s1"', self.cards.get('call for', ''))
        self.assertIn('time_1_s4"', self.cards.get("it's time to do", ''))


class JumpBuildTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.project = self.root / 'dictionary'
        source = self.root / 'base.txt'
        source.write_bytes(b'AZ\n<p>Arizona</p>\n</>\n')
        split_dictionary(source, self.project)
        self.target = self.root / 'out' / 'Book.mdx'

    def test_invalid_redirects_fail_before_pack(self):
        links = self.project / 'entries-links'
        links.mkdir()
        for record, message in (
            ('A-Z\n@@@LINK=AZ\n</>\n', 'Conflicting redirect key'),
            ('alias\n@@@LINK=missing\n</>\n', 'Invalid redirect target'),
            ('alias\n@@@LINK=AZ\n</>\n(a)lias\n@@@LINK=AZ\n</>\n', 'Conflicting redirect key'),
        ):
            with self.subTest(record=record):
                (links / 'test.txt').write_text(record, encoding='utf-8')
                with self.assertRaisesRegex(ValueError, message):
                    build_dictionary(self.project, self.target, None,
                                     pack_runner=lambda *args: self.fail('packed invalid redirects'))
                self.assertFalse(self.target.with_suffix('.txt').exists())

    def test_document_failure_preserves_accepted_snapshot(self):
        features = self.root / 'features.txt'
        features.write_text('Guide', encoding='utf-8')
        (self.target.parent / 'features.txt').mkdir(parents=True)
        snapshot = self.root / 'md5.txt'
        snapshot.write_text('previous snapshot', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Cannot copy build document'):
            build_dictionary(self.project, self.target, None, md5_file=snapshot,
                             update_md5=True, features_file=features,
                             pack_runner=lambda *args: self.fail('packed with invalid output path'))
        self.assertEqual(snapshot.read_text(encoding='utf-8'), 'previous snapshot')

    def test_snapshot_only_tracks_files_with_the_dictionary_prefix(self):
        features = self.root / 'features.txt'
        notes = self.root / 'release_notes.txt'
        for path in (features, notes):
            path.write_text(path.name, encoding='utf-8')
        resources = self.root / 'resources'
        resources.mkdir()
        for name in ('LDOCE6EnEn.css', 'readme.txt'):
            (resources / name).write_text(name, encoding='utf-8')
        snapshot = self.root / 'md5.txt'
        for directory, update in (('first', True), ('second', False)):
            output = self.root / directory
            output.mkdir()
            (output / 'LDOCE6EnEn.mdd').write_bytes(b'mdd')
            notes.write_text(directory, encoding='utf-8')
            build_dictionary(self.project, output / 'LDOCE6EnEn.mdx', None,
                             md5_file=snapshot, update_md5=update, resources=resources,
                             features_file=features, release_notes_file=notes,
                             pack_runner=lambda source, target, reference: target.write_bytes(b'mdx'))
            names = [line.split(' *', 1)[1] for line in snapshot.read_text(encoding='utf-8').splitlines()]
            self.assertEqual(names, ['LDOCE6EnEn.css', 'LDOCE6EnEn.mdd', 'LDOCE6EnEn.mdx', 'LDOCE6EnEn.txt'])
            output_snapshot_bytes = (output / snapshot.name).read_bytes()
            snapshot_bytes = snapshot.read_bytes()
            self.assertTrue(output_snapshot_bytes.startswith(snapshot_bytes))
            suffix = output_snapshot_bytes[len(snapshot_bytes):].decode('utf-8')
            if suffix:
                self.assertTrue(suffix.startswith('\n# Build info\n'))
            self.assertEqual((output / notes.name).read_bytes(), notes.read_bytes())
            self.assertTrue((output / features.name).is_file())
            self.assertTrue((output / 'readme.txt').is_file())
