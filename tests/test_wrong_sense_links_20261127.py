"""Regression tests for wrong-sense cross-reference links (2026-11-27).

35 links from MDX_CONTENT_REVIEW_2026-11-26.md §4.1 pointed at the wrong
sense of the target entry (the displayed sense number matched the sense the
link actually landed on, but the phrase belongs to a different sense). A
36th case, pump -> hand "all hands to the pumps", is the same wrong link
(same anchor, same idiom variant) in another record, found while checking
every occurrence of each wrong anchor. gold -> strike is NOT included: it
is a suspect, not a confirmed bug.

For each case the test checks two things, both semantic:
  1. the source record's link for that phrase points at the new anchor and
     displays the correct sense number;
  2. the text immediately after the new anchor in the target record contains
     the phrase, i.e. the reader lands on the sense the phrase belongs to.
"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for

PROJECT = ROOT / 'dictionary'

CASES = [
    {'source_key': 'beam', 'source_id': 'r003568', 'phrase': 'broad in the beam', 'target_key': 'broad', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_broad_1_s1', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_broad_1_s16', 'displayed_sense': 1, 'correct_sense': 11},
    {'source_key': 'best', 'source_id': 'r003958', 'phrase': 'the best/better part of', 'target_key': 'part', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_part_1_s9', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_part_1_s16', 'displayed_sense': 6, 'correct_sense': 9},
    {'source_key': 'big', 'source_id': 'r004083', 'phrase': 'think big', 'target_key': 'think', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_think_1_s72', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_think_1_s71', 'displayed_sense': 39, 'correct_sense': 38},
    {'source_key': 'blow', 'source_id': 'r004648', 'phrase': 'strike a blow for somebody/something', 'target_key': 'strike', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_strike_1_s18', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_strike_1_s26', 'displayed_sense': 13, 'correct_sense': 17},
    {'source_key': 'bothered', 'source_id': 'r005116', 'phrase': 'hot and bothered', 'target_key': 'hot', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_hot_1_s20', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_hot_1_s19', 'displayed_sense': 12, 'correct_sense': 11},
    {'source_key': 'deck', 'source_id': 'r011495', 'phrase': 'all hands on deck', 'target_key': 'hand', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_hand_1_s76', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_hand_1_s73', 'displayed_sense': 39, 'correct_sense': 37},
    {'source_key': 'dinner', 'source_id': 'r012477', 'phrase': "more something than you've had hot dinners", 'target_key': 'hot', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_hot_1_s55', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_hot_1_s54', 'displayed_sense': 30, 'correct_sense': 29},
    {'source_key': 'eye', 'source_id': 'r015856', 'phrase': 'in the public eye', 'target_key': 'public', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_public_1_s4', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_public_1_s16', 'displayed_sense': 4, 'correct_sense': 11},
    {'source_key': 'feet', 'source_id': 'r016399', 'phrase': 'feet of clay', 'target_key': 'foot', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_foot_1_s49', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_foot_1_s52', 'displayed_sense': 26, 'correct_sense': 27},
    {'source_key': 'finger', 'source_id': 'r016714', 'phrase': 'have green fingers', 'target_key': 'green', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_green_1_s13', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_green_1_s12', 'displayed_sense': 10, 'correct_sense': 9},
    {'source_key': 'finger', 'source_id': 'r016714', 'phrase': 'have sticky fingers', 'target_key': 'sticky', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_sticky_s7', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_sticky_s6', 'displayed_sense': 6, 'correct_sense': 5},
    {'source_key': 'fire', 'source_id': 'r016744', 'phrase': 'get on like a house on fire', 'target_key': 'house', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_house_1_s24', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_house_1_s21', 'displayed_sense': 13, 'correct_sense': 11},
    {'source_key': 'fire', 'source_id': 'r016744', 'phrase': 'set the world on fire', 'target_key': 'world', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_world_1_s35', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_world_1_s44', 'displayed_sense': 22, 'correct_sense': 26},
    {'source_key': 'head', 'source_id': 'r020818', 'phrase': "turn somebody's head", 'target_key': 'turn', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_turn_1_s25', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_turn_1_s24', 'displayed_sense': 18, 'correct_sense': 17},
    {'source_key': 'horn', 'source_id': 'r021859', 'phrase': 'blow your own trumpet/horn', 'target_key': 'blow', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_blow_1_s31', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_blow_1_s27', 'displayed_sense': 21, 'correct_sense': 19},
    {'source_key': 'horn', 'source_id': 'r021859', 'phrase': 'lock horns', 'target_key': 'lock', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_lock_1_s7', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_lock_1_s10', 'displayed_sense': 6, 'correct_sense': 7},
    {'source_key': 'join', 'source_id': 'r024742', 'phrase': 'join/combine forces', 'target_key': 'force', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_force_1_s13', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_force_1_s12', 'displayed_sense': 10, 'correct_sense': 9},
    {'source_key': 'long-term', 'source_id': 'r026980', 'phrase': 'in the long term', 'target_key': 'term', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_term_1_s6', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_term_1_s9', 'displayed_sense': 4, 'correct_sense': 6},
    {'source_key': 'money', 'source_id': 'r029702', 'phrase': 'give somebody a (good) run for their money', 'target_key': 'run', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_run_2_s18', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_run_2_s23', 'displayed_sense': 11, 'correct_sense': 12},
    {'source_key': 'money', 'source_id': 'r029702', 'phrase': 'have a (good) run for your money', 'target_key': 'run', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_run_2_s22', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_run_2_s25', 'displayed_sense': 12, 'correct_sense': 13},
    {'source_key': 'much', 'source_id': 'r030206', 'phrase': 'so much the better', 'target_key': 'better', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_better_3_s3', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_better_3_s8', 'displayed_sense': 2, 'correct_sense': 4},
    {'source_key': 'nature', 'source_id': 'r030739', 'phrase': 'be/become second nature (to somebody)', 'target_key': 'second', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_second_1_s16', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_second_1_s19', 'displayed_sense': 10, 'correct_sense': 11},
    {'source_key': 'pipe', 'source_id': 'r034898', 'phrase': 'exhaust pipe', 'target_key': 'exhaust', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_exhaust_2_s2', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_exhaust_2_s1', 'displayed_sense': 2, 'correct_sense': 1},
    {'source_key': 'place', 'source_id': 'r035013', 'phrase': 'have/take pride of place', 'target_key': 'pride', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_pride_1_s8', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_pride_1_s11', 'displayed_sense': 6, 'correct_sense': 7},
    {'source_key': 'roll', 'source_id': 'r039510', 'phrase': 'set/start/keep the ball rolling', 'target_key': 'ball', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_ball_1_s6', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_ball_1_s9', 'displayed_sense': 5, 'correct_sense': 6},
    {'source_key': 'roll', 'source_id': 'r039510', 'phrase': 'heads will roll', 'target_key': 'head', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_head_1_s64', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_head_1_s67', 'displayed_sense': 36, 'correct_sense': 37},
    {'source_key': 'roll', 'source_id': 'r039510', 'phrase': 'let the good times roll', 'target_key': 'let', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_let_1_s34', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_let_1_s37', 'displayed_sense': 20, 'correct_sense': 21},
    {'source_key': 'rough', 'source_id': 'r039678', 'phrase': 'cut up rough', 'target_key': 'cut', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_cut_1_s6', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_cut_1_s156', 'displayed_sense': 6, 'correct_sense': 4},
    {'source_key': 'salt', 'source_id': 'r040203', 'phrase': 'rub salt into the wound', 'target_key': 'rub', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_rub_1_s9', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_rub_1_s8', 'displayed_sense': 7, 'correct_sense': 6},
    {'source_key': 'set', 'source_id': 'r041525', 'phrase': 'set something to music', 'target_key': 'music', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_music_s1', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_music_s7', 'displayed_sense': 1, 'correct_sense': 5},
    {'source_key': 'set', 'source_id': 'r041525', 'phrase': 'set the world on fire/alight', 'target_key': 'world', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_world_1_s35', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_world_1_s44', 'displayed_sense': 22, 'correct_sense': 26},
    {'source_key': 'set', 'source_id': 'r041525', 'phrase': 'set the world to rights', 'target_key': 'world', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_world_1_s37', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_world_1_s46', 'displayed_sense': 23, 'correct_sense': 27},
    {'source_key': 'tie', 'source_id': 'r047273', 'phrase': "somebody's hands are tied", 'target_key': 'hand', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_hand_1_s82', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_hand_1_s81', 'displayed_sense': 44, 'correct_sense': 43},
    {'source_key': 'twice', 'source_id': 'r048681', 'phrase': 'think twice', 'target_key': 'think', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_think_1_s10', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_think_1_s9', 'displayed_sense': 8, 'correct_sense': 7},
    {'source_key': 'water', 'source_id': 'r051072', 'phrase': 'in hot water', 'target_key': 'hot', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_hot_1_s15', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_hot_1_s14', 'displayed_sense': 10, 'correct_sense': 9},
    {'source_key': 'pump', 'source_id': 'r037107', 'phrase': 'all hands to the pumps', 'target_key': 'hand', 'old_anchor': '6504937708254a64972bf4d4ccdfcc9d_hand_1_s76', 'new_anchor': '6504937708254a64972bf4d4ccdfcc9d_hand_1_s73', 'displayed_sense': 39, 'correct_sense': 37},
]

def _bodies(key):
    return source_for(PROJECT).bodies(key)


def _plain(text):
    text = re.sub(r'<[^>]+>', ' ', text)
    return re.sub(r'\s+', ' ', text).strip()


def _tokens(text):
    """Lowercased word tokens; a slash token counts as the set of its parts."""
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'[^\w/\'\-]+', ' ', text.lower())
    return [set(t.split('/')) for t in text.split() if t]


def _phrase_tokens(phrase):
    """Token sets for a phrase; parenthetical parts (e.g. '(good)') are optional."""
    phrase = re.sub(r'\s*\([^)]*\)', ' ', phrase)
    return [set(t.split('/')) for t in re.sub(r'[^\w/\'\-]+', ' ', phrase.lower()).split() if t]


def _contains_phrase(text, phrase):
    """True when the phrase's tokens appear in order in text, allowing a token
    to match either side of a slash and up to two skipped tokens (parenthetical
    variants such as '(good)' in the target text)."""
    want = _phrase_tokens(phrase)
    have = _tokens(text)
    n = len(want)
    for i in range(len(have) - n + 1):
        if all(have[i + k] & want[k] for k in range(n)):
            return True
    for i in range(len(have)):
        if not (have[i] & want[0]):
            continue
        j, k, skipped = i, 0, 0
        while k < n and j < len(have):
            if have[j] & want[k]:
                k += 1
                j += 1
            else:
                skipped += 1
                j += 1
                if skipped > 2 or j - i > n + 4:
                    break
        if k == n:
            return True
    return False


_LINK_RE = re.compile(r'<a href="entry://([^"#]*)(?:#([^"]+))?"[^>]*>(.*?)</a>', re.S)
_REF_SENSE_RE = re.compile(r'<span class="refsensenum">\((\d+)\)</span>')


class WrongSenseLinkTests(unittest.TestCase):
    def test_rough_crossref_names_the_phrasal_verb(self):
        anchor = '6504937708254a64972bf4d4ccdfcc9d_cut_1_s156'
        target = f'entry://cut#{anchor}'
        labels = [re.sub(r'<[^>]+>', '', link.group(3)).strip() for body in _bodies('rough')
                  for link in _LINK_RE.finditer(body)
                  if f'entry://{link.group(1)}#{link.group(2)}' == target]
        self.assertEqual(labels, ['at cut up(4)'])

    def test_links_point_to_correct_sense(self):
        for case in CASES:
            with self.subTest(source=case['source_key'], phrase=case['phrase']):
                found = []
                for body in _bodies(case['source_key']):
                    for link in _LINK_RE.finditer(body):
                        if link.group(1) != case['target_key']:
                            continue
                        # The phrase is the reflex text after the last '→'
                        # immediately before this link (links in one crossref
                        # tail sit next to each other, so a wide window would
                        # also match the neighbouring phrase).
                        arrow = body.rfind('→', 0, link.start())
                        start = arrow + 1 if arrow >= 0 else max(0, link.start() - 400)
                        before = _plain(body[start:link.start()])
                        if _contains_phrase(before, case['phrase']):
                            found.append(link)
                self.assertEqual(len(found), 1,
                                 f"{case['source_key']}: expected exactly one link for "
                                 f"'{case['phrase']}', found {len(found)}")
                link = found[0]
                self.assertEqual(link.group(2), case['new_anchor'],
                                 f"{case['source_key']}: link for '{case['phrase']}' "
                                 f"still points at {link.group(2)}")
                sense = _REF_SENSE_RE.search(link.group(3))
                self.assertIsNotNone(sense, f"{case['source_key']}: no refsensenum in link")
                self.assertEqual(int(sense.group(1)), case['correct_sense'],
                                 f"{case['source_key']}: link displays sense "
                                 f"{sense.group(1)}, expected {case['correct_sense']}")

    def test_target_anchor_lands_on_phrase(self):
        for case in CASES:
            with self.subTest(target=case['target_key'], phrase=case['phrase']):
                landing = []
                for body in _bodies(case['target_key']):
                    marker = f'<a name="{case["new_anchor"]}"></a>'
                    pos = body.find(marker)
                    if pos < 0:
                        continue
                    nxt = body.find('<a name="', pos + len(marker))
                    landing.append(body[pos + len(marker):nxt if nxt >= 0 else len(body)])
                self.assertEqual(len(landing), 1,
                                 f"{case['target_key']}: anchor {case['new_anchor']} "
                                 f"found in {len(landing)} records")
                self.assertTrue(_contains_phrase(landing[0], case['phrase']),
                                f"{case['target_key']}: text after anchor "
                                f"{case['new_anchor']} does not contain "
                                f"'{case['phrase']}': {_plain(landing[0])[:200]}")


if __name__ == '__main__':
    unittest.main()

