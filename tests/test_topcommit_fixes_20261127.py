"""Regression tests for the top-commit review fixes, 2026-11-27.

Covers the generator root causes fixed in tools/generate_lexical_units.py
and tools/generate_collocations.py for the 70 confirmed bugs in
~/workspace/mdx-content-review/review-top-commit/TOP_COMMIT_REVIEW_2026-11-27.md:

  Class A  placeholder dropped out of a slash group, mis-grouping the rest
  Class B  trailing sentence comma kept in a card key
  Class C  raw "&amp;" in a card key
  Class F  single-word reviewed slash expansions dropped as aliases
  Class G  def nested inside a <span class="subsense"> missed by the extractor

Unit tests exercise the generator functions directly and pass on the fixed
generators.  File-content tests read dictionary/entries-jumps/ and
dictionary/entries-links/; they FAIL on the pre-fix files (HEAD 2c771d2)
and PASS once the hand-edit of those files lands.  The file-content
parsers are deliberately lenient about duplicate card keys (a separate
existing-test concern) so they measure content, not file hygiene.
"""
import json
import re
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

import generate_collocations as gc
import generate_lexical_units as glu
from content_test_source import source_for
from lookup_keys import auxiliary_records


def _strip_tags(html):
    return re.sub(r'<[^>]+>', '', html).strip()


class PlaceholderSlashGroupTests(unittest.TestCase):
    """Fix 1: slash-group-aware placeholder removal (Class A root cause)."""

    def test_must_fix_cases(self):
        cases = {
            "draw/paint a/somebody's picture": 'draw/paint a picture',
            "on somebody's/the doorstep": 'on the doorstep',
            'Elvis/somebody/something has left the building': 'Elvis has left the building',
            "do your/somebody's hair/nails/make-up etc": 'do your hair/nails/make-up',
            "come to the/somebody's rescue": 'come to the rescue',
            "fly/slip under somebody's/the radar": 'fly/slip under the radar',
            "by somebody's/some/many calculations": 'by some/many calculations',
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(glu.to_canonical_key(raw), expected)

    def test_further_class_a_cases_fixed_by_the_same_rule(self):
        cases = {
            'do all right (for yourself/herself etc)': 'do all right for herself',
            'put yourself/your neck on the line (for somebody)': 'put your neck on the line for',
            'find yourself/your mind etc doing something': 'find your mind doing',
            'dedicate yourself/your life to something': 'dedicate your life to',
            'adapt yourself/itself etc (to something)': 'adapt itself to',
            'retreat into yourself/your shell/fantasy etc': 'retreat into your shell/fantasy',
            'put one/something over on somebody': 'put one over on',
            "I'll tell you something/one thing/another thing": "I'll tell you one thing/another thing",
            "a/somebody's penchant for something": 'a penchant for',
            "make a/somebody's pitch (for something)": 'make a pitch for',
            "the/somebody's few days/weeks etc": 'the few days/weeks',
            "stoop to somebody's/that level": 'stoop to that level',
            "jam somebody's/the switchboard": 'jam the switchboard',
            "light the/somebody's way": 'light the way',
            "mortgage the/somebody's future": 'mortgage the future',
            "pull the/somebody's strings": 'pull the strings',
            "on your/somebody's mind": 'on your mind',
            "blow your/somebody's brains out": 'blow your brains out',
            "your/somebody's bread and butter": 'your bread and butter',
            "fall flat on your/something's face": 'fall flat on your face',
            "in this/somebody's neck of the woods": 'in this neck of the woods',
            "on somebody's/the radar (screen)": 'on the radar screen',
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(glu.to_canonical_key(raw), expected)

    def test_quantifier_contrast_keeps_the_placeholder(self):
        # "something" contrasted with nothing/anything/everything is a
        # genuine alternative, not a placeholder slot to drop.
        self.assertEqual(
            glu.to_canonical_key('there is something/nothing sinister about somebody/something'),
            'there is something/nothing sinister about',
        )
        self.assertEqual(
            glu.to_canonical_key('have anything/nothing/something to say'),
            'have anything/nothing/something to say',
        )
        self.assertEqual(
            glu.to_canonical_key('say nothing/anything/something (about something)'),
            'say nothing/anything/something about',
        )

    def test_documented_fallback_keeps_the_placeholder(self):
        self.assertEqual(glu.to_canonical_key("the/somebody's Saviour"), "the/somebody's Saviour")
        self.assertEqual(
            glu.to_canonical_key("the/somebody's unconscious"), "the/somebody's unconscious"
        )

    def test_legitimate_near_misses_unchanged(self):
        self.assertEqual(glu.to_canonical_key('prick yourself/prick your finger'),
                         'prick/prick your finger')
        self.assertEqual(glu.to_canonical_key('collect yourself/collect your thoughts'),
                         'collect/collect your thoughts')
        self.assertEqual(glu.to_canonical_key('have something/be written all over your face'),
                         'have/be written all over your face')
        self.assertEqual(glu.to_canonical_key('a/one quarter of'), 'a/one quarter of')

    def test_whole_phrase_slashes_left_to_the_hand_edit(self):
        # These Class A items cannot be fixed by a clean token-level rule:
        # the slash separates whole phrases, so the old output is preserved
        # and the hand-edit of the jump/link files owns the correction.
        self.assertEqual(
            glu.to_canonical_key('go fuck yourself/himself/themselves etc'),
            'go fuck/himself/themselves',
        )
        self.assertEqual(
            glu.to_canonical_key('knock some sense into somebody/into somebody\'s head'),
            'knock some sense into/into head',
        )
        self.assertEqual(
            glu.to_canonical_key('there is something wrong/something is wrong'),
            'there is wrong/is wrong',
        )


class TrailingCommaTests(unittest.TestCase):
    """Fix 2: trailing punctuation in canonical keys (Class B root cause)."""

    def test_class_b_cases(self):
        cases = {
            'do somebody/something no favours,': 'do no favours',
            'for fear (that),': 'for fear that',
            'I, for one,...': 'I, for one',
            "look who's talking,": "look who's talking",
            'the/your mind boggles,': 'the/your mind boggles',
            "it's one thing to..., (it's) another thing to...,": "it's one thing to, it's another thing to",
            'send/give your love (to somebody),': 'send/give your love to',
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(glu.to_canonical_key(raw), expected)

    def test_aliases_lose_the_trailing_comma_too(self):
        aliases = glu.generate_aliases(
            'send/give your love to', 'send/give your love (to somebody),'
        )
        self.assertIn('send your love to', aliases)
        self.assertIn('give your love', aliases)
        for alias in aliases:
            self.assertFalse(alias.endswith(','), f'Trailing comma left in alias: {alias!r}')
            self.assertNotIn(' ,', alias, f'Space before comma left in alias: {alias!r}')

    def test_internal_commas_kept(self):
        self.assertEqual(glu.to_canonical_key('if the cap fits, wear it'),
                         'if the cap fits, wear it')
        self.assertEqual(glu.to_canonical_key('I, for one'), 'I, for one')

    def test_abbreviation_periods_kept(self):
        for raw in ('Gov.', 'Prof.', 'on the q.t.', "the good ol' U.S. of A."):
            with self.subTest(raw=raw):
                self.assertEqual(glu.to_canonical_key(raw), raw)

    def test_trailing_comma_family_suspects_get_cleaner_keys(self):
        # S-1-S-8 have no single clean form, but the space-before-comma and
        # trailing-comma cleanup still applies to them on regeneration.
        self.assertEqual(glu.to_canonical_key('once a ..., always a ...'), 'once a, always a')
        self.assertEqual(glu.to_canonical_key('part something, part something'), 'part, part')
        self.assertEqual(glu.to_canonical_key("it's ... , Jim, but not as we know it"),
                         "it's, Jim, but not as we know it")


class HtmlEntityTests(unittest.TestCase):
    """Fix 3: raw "&amp;" in keys (Class C root cause)."""

    def test_canonical_key_is_html_unescaped(self):
        self.assertEqual(glu.to_canonical_key('the V &amp; A'), 'the V & A')
        self.assertEqual(glu.to_canonical_key('fish &amp; chips'), 'fish & chips')

    def test_aliases_contain_no_raw_entities(self):
        aliases = glu.generate_aliases('the V & A', 'the V & A')
        for alias in aliases:
            self.assertNotIn('&amp;', alias)
            self.assertNotIn('&lt;', alias)
            self.assertNotIn('&gt;', alias)


class ReviewedSingleWordAliasTests(unittest.TestCase):
    """Fix 4: single-word expansions from reviewed templates (Class F)."""

    def aliases(self, seed):
        return set(glu.generate_aliases(glu.to_canonical_key(seed), seed))

    def test_eleven_missing_branches(self):
        cases = {
            '10-/15-/20– denier': {'10-denier', '15-denier', '20-denier'},
            '12-/16-/20- bore': {'12-bore', '16-bore', '20-bore'},
            'wide-/narrow-/fine- bore': {'wide-bore', 'narrow-bore', 'fine-bore'},
            'two-storied/five storied': {'two-storied'},
            'descendants/the descendants of': {'descendants'},
        }
        for seed, expected in cases.items():
            with self.subTest(seed=seed):
                self.assertTrue(expected <= self.aliases(seed),
                                f'{expected - self.aliases(seed)} missing for {seed!r}')

    def test_other_single_word_expansions_are_conflict_filtered(self):
        # 17 single-word reviewed expansions exist in total.  The 6 that are
        # not among the 11 missing branches are all neutralised by the
        # build's existing conflict filters, so keeping them is harmless:
        # Lord/adapt/fill/ouster/say are manifest headwords, and "services"
        # is already a jump-card key.
        existing = glu.load_existing_keys(ROOT / 'dictionary')
        manifest_cf = {k.casefold() for k in existing['manifest']}
        for word in ('Lord', 'adapt', 'fill', 'ouster', 'say'):
            with self.subTest(word=word):
                self.assertIn(word.casefold(), manifest_cf,
                              f'{word} should be a manifest key, not a new link')
        cards = set()
        for name in ('lexical_units', 'collocations', 'phrasal_verbs',
                     'prep_collocations', 'propforms'):
            for rec in (ROOT / 'dictionary/entries-jumps' / f'{name}.txt').read_text(
                    encoding='utf-8').split('</>\n'):
                if rec.strip():
                    cards.add(rec.split('\n', 1)[0].strip().casefold())
        self.assertIn('services', cards)


class SubsenseDefTests(unittest.TestCase):
    """Fix 5: def nested inside <span class="subsense"> (Class G root cause)."""

    @classmethod
    def setUpClass(cls):
        cls.stop = cls._record('part-480.txt', 'stop')
        cls.wipe = cls._record('part-556.txt', 'wipe')

    @staticmethod
    def _record(shard, key):
        text = (ROOT / 'dictionary/entries' / shard).read_text(encoding='utf-8')
        for rec in text.split('</>\n'):
            if rec.startswith(key + '\n'):
                return rec.split('\n', 1)[1].replace('\n', '')
        raise AssertionError(f'{key} record not found in {shard}')

    def _sense_span(self, flat, anchor_suffix):
        anchor = '6504937708254a64972bf4d4ccdfcc9d_' + anchor_suffix
        i = flat.find(f'<a name="{anchor}"></a>')
        self.assertNotEqual(i, -1, f'anchor {anchor_suffix} not found')
        j = flat.find('<span class="sense', i)
        html, _ = glu.extract_span_at(flat, j)
        self.assertIsNotNone(html, f'sense span for {anchor_suffix} not found')
        return html

    def test_stop_sense_3_def_found_inside_subsense(self):
        html = self._sense_span(self.stop, 'stop_1_s3')
        self.assertIn('to not walk, move, or travel anymore',
                      _strip_tags(gc._find_direct_def(html)))

    def test_stop_other_senses_unchanged(self):
        expected = {
            'stop_1_s2': 'to prevent someone from doing something',
            'stop_1_s4': 'to pause in an activity, journey etc',
            'stop_1_s5': "to stay somewhere for a short time",
        }
        for anchor, text in expected.items():
            with self.subTest(anchor=anchor):
                html = self._sense_span(self.stop, anchor)
                self.assertIn(text, _strip_tags(gc._find_direct_def(html)))

    def test_wipe_sense_2_unchanged_and_sense_1_first_subsense(self):
        html = self._sense_span(self.wipe, 'wipe_1_s2')
        self.assertIn('to remove liquid, dirt, or marks by wiping',
                      _strip_tags(gc._find_direct_def(html)))
        # Standalone, _find_direct_def returns the first subsense def (1a);
        # the position-aware path below is what selects 1b for "wipe on".
        html1 = self._sense_span(self.wipe, 'wipe_1_s1')
        self.assertIn('to rub a surface with something in order to remove dirt',
                      _strip_tags(gc._find_direct_def(html1)))

    def test_enclosing_def_selects_the_preceding_subsense(self):
        cases = [
            (self.stop, 'stop to do something', 'propform',
             'to not walk, move, or travel anymore'),
            (self.stop, 'stop and do something', 'propform',
             'to not walk, move, or travel anymore'),
            (self.stop, 'stop at/outside/in etc', 'propformprep',
             'to not walk, move, or travel anymore'),
            (self.stop, 'stop for', 'propformprep',
             'to not walk, move, or travel anymore'),
            (self.wipe, 'wipe something on something', 'propform',
             'to clean something by rubbing it against a surface'),
            (self.wipe, 'wipe something with something', 'propform',
             'to rub a surface with something in order to remove dirt'),
            (self.wipe, 'wipe something off/from etc something', 'propform',
             'to remove liquid, dirt, or marks by wiping'),
        ]
        for flat, phrase, cls_name, expected in cases:
            with self.subTest(phrase=phrase):
                pos = flat.find(f'<span class="{cls_name}">{phrase}</span>')
                self.assertNotEqual(pos, -1, f'{phrase} span not found')
                self.assertIn(expected, _strip_tags(gc._extract_enclosing_def(flat, pos)))

    def test_def_inside_a_non_subsense_span_is_not_picked_up(self):
        # Depth-2 via subsense only: a def nested in any other span must
        # not leak in (e.g. a following sense's def).
        container = ('<span class="sense">'
                     '<span class="gramexa"><span class="def">wrong def</span></span>'
                     '</span>')
        self.assertEqual(gc._find_direct_def(container), '')


def _read_jump_files():
    """card key -> [bodies]; lenient about duplicate keys in mid-edit files."""
    cards = {}
    for path in sorted((ROOT / 'dictionary/entries-jumps').glob('*.txt')):
        for rec in path.read_text(encoding='utf-8').split('</>\n'):
            if rec.strip():
                key, body = rec.split('\n', 1)
                cards.setdefault(key.strip(), []).append(body)
    return cards


def _read_link_files():
    """alias -> target over all entries-links files."""
    links = {}
    for path in sorted((ROOT / 'dictionary/entries-links').glob('*.txt')):
        for rec in path.read_text(encoding='utf-8').split('</>\n'):
            if rec.strip():
                key, body = rec.split('\n', 1)
                links.setdefault(key.strip(), body.strip().removeprefix('@@@LINK='))
    return links


def _refline_lines(cards):
    for bodies in cards.values():
        for body in bodies:
            for line in body.splitlines():
                if line.startswith('<div class="refline">'):
                    yield line


class TopCommitFileContentTests(unittest.TestCase):
    """File-content assertions: fail on pre-fix files, pass on fixed files."""

    @classmethod
    def setUpClass(cls):
        cls.cards = _read_jump_files()
        cls.links = _read_link_files()

    def _reachable(self, phrase):
        return phrase in self.cards or phrase in self.links

    def test_class_a_correct_keys_exist_as_cards(self):
        # Review §4.1 "Correct key" column.  Two keys have a legitimate
        # either/or with the generator's quantifier-keep policy, so either
        # the review's key or the keep-all key counts.
        correct_keys = [
            'draw/paint a picture', 'make a pitch for', 'a penchant for',
            'the right', 'the left', 'on the doorstep', 'on the radar screen',
            'on your mind', 'light the way', 'pull the strings',
            'mortgage the future', 'jam the switchboard',
            'fly/slip under the radar', 'in this neck of the woods',
            'your bread and butter', 'do your hair/nails/make-up',
            'gather your strength/your thoughts', 'come to the rescue',
            'blow your brains out', 'fall flat on your face',
            'do all right for herself', 'put your neck on the line for',
            'the few days/weeks', 'stoop to that level', 'find your mind doing',
            'dedicate your life to', 'adapt itself to', 'by some/many calculations',
            'Elvis has left the building', 'go fuck yourself/himself/themselves',
            'retreat into your shell/fantasy', 'put one over on',
            "knock some sense into somebody's head", 'find it in your heart to do',
            "I'll tell you one thing/another thing",
            'meet/talk to/explain face to face',
            'there is something/nothing sinister about', 'there is something wrong',
        ]
        for key in correct_keys:
            with self.subTest(key=key):
                self.assertTrue(key in self.cards, f'Class A correct key missing as a card: {key!r}')
        for either in (
            ('say nothing/anything about', 'say nothing/anything/something about'),
            ('have anything/nothing to say', 'have anything/nothing/something to say'),
        ):
            with self.subTest(key=either):
                self.assertTrue(any(k in self.cards for k in either),
                                f'Neither Class A key present: {either}')

    def test_class_a_wrong_keys_gone(self):
        # Review §4.1 "Wrong key" column (39 keys; #38's wrong key is
        # identical to its correct key, so it is excluded here).  Every one
        # was a card key at HEAD; a rename fix must remove it.
        wrong_keys = [
            'draw/paint a/picture', 'make a/pitch for', 'a/penchant for',
            'the right/right', 'the left/left', 'on/the doorstep',
            'on/the radar screen', 'on your/mind', 'light the/way',
            'pull the/strings', 'mortgage the/future', 'jam/the switchboard',
            'fly/slip under/the radar', 'in this/neck of the woods',
            'your/bread and butter', 'do your/hair/nails/make-up',
            'gather/your strength/your thoughts', 'come to the/rescue',
            'blow your/brains out', 'fall flat on your/face',
            'say nothing/anything/about', 'do all right for/herself',
            'put/your neck on the line for', 'the/few days/weeks',
            'stoop to/that level', 'find/your mind doing',
            'dedicate/your life to', 'adapt/itself to',
            'by/some/many calculations', 'Elvis/has left the building',
            'go fuck/himself/themselves', 'retreat into/your shell/fantasy',
            'put one/over on', 'knock some sense into/into head',
            'find it in your heart/to do',
            "I'll tell you/one thing/another thing",
            'have anything/nothing/to say', 'there is/nothing sinister about',
            'there is wrong/is wrong',
        ]
        for key in wrong_keys:
            with self.subTest(key=key):
                self.assertTrue(key not in self.cards, f'Wrong Class A key still a card: {key!r}')

    def test_class_a_unreachable_phrases_now_reachable(self):
        # Review §4.1 "Correct phrase(s) unreachable" column.
        phrases = [
            'make a pitch for', 'a penchant for', 'on your mind', 'light the way',
            'pull the strings', 'mortgage the future', 'your bread and butter',
            'do your hair', 'do your nails', 'do your make-up',
            'come to the rescue', "come to somebody's rescue",
            'fall flat on your face', 'do all right for herself',
            'do all right for yourself', 'put your neck on the line for',
            'put your neck on the line', 'find your mind doing',
            'dedicate your life to', 'go fuck himself', 'go fuck themselves',
            'go fuck yourself', 'retreat into your fantasy',
            "knock some sense into somebody's head", 'find it in your heart to do',
            'have something to say', 'talk face to face',
            'there is nothing sinister about', 'there is something sinister about',
            'there is something wrong', 'something is wrong',
        ]
        for phrase in phrases:
            with self.subTest(phrase=phrase):
                self.assertTrue(self._reachable(phrase),
                                f'Phrase still unreachable as card or alias: {phrase!r}')

    def test_class_a_spurious_aliases_gone(self):
        # Each of these was, at HEAD, a link pointing only at a buggy
        # Class A card key.  (Strings that are also legitimate lookups
        # elsewhere, e.g. "jam", "to do", "find doing", are not asserted.)
        spurious = [
            'draw picture', 'paint picture', 'make a for', 'make pitch',
            'make pitch for', 'a for', 'penchant for', 'on doorstep',
            'on radar screen', 'fly under radar', 'slip under radar',
            'do your', 'do hair', 'do nails', 'do make-up', 'blow your',
            'say about', 'do all right herself', 'stoop to level',
            'your mind doing', 'your life to', 'put one', 'put over on',
            'have to say', 'talk to face to face', 'there is sinister about',
            'there is wrong', 'Elvis left the building', 'has left the building',
            'in neck of the woods', 'in this', 'few days', 'few weeks',
            'into head',
        ]
        for alias in spurious:
            with self.subTest(alias=alias):
                self.assertTrue(alias not in self.links, f'Spurious alias still present: {alias!r}')
                self.assertTrue(alias not in self.cards, f'Spurious alias still present as card: {alias!r}')

    def test_class_b_clean_keys_exist_and_comma_keys_gone(self):
        clean = ['do no favours', 'for fear that', 'I, for one',
                 "look who's talking", 'the mind boggles',
                 "it's one thing to, it's another thing to", 'send your love to',
                 'give your love', 'send your love']
        for key in clean:
            with self.subTest(key=key):
                self.assertTrue(self._reachable(key), f'Clean form unreachable: {key!r}')
        for bad in ['do no favours,', 'for fear that,', 'I, for one,',
                    "look who's talking,", 'the/your mind boggles,',
                    "it's one thing to , it's another thing to ,"]:
            with self.subTest(key=bad):
                self.assertTrue(bad not in self.cards, f'Trailing-comma key still present: {bad!r}')
                self.assertTrue(bad not in self.links, f'Trailing-comma alias still present: {bad!r}')

    def test_class_c_entity_key_gone(self):
        self.assertTrue('the V & A' in self.cards)
        self.assertTrue('the V &amp; A' not in self.cards)
        for key in self.cards:
            self.assertNotIn('&amp;', key, f'Raw entity left in card key: {key!r}')
        for key in self.links:
            self.assertNotIn('&amp;', key, f'Raw entity left in link key: {key!r}')

    def test_class_e_aliases_have_headword_orthvar_evidence(self):
        project = ROOT / 'dictionary'
        variants = dict(auxiliary_records(project / 'entries-links/spelling_variant_links.txt'))
        for alias, target, orthvar in (
            ('narky', 'narked', ' nark‧y'),
            ('non-unionized', 'non-union', ' ˌnon-ˈunionized'),
            ('unchanged', 'unchanging', ' un‧changed'),
        ):
            with self.subTest(alias=alias):
                self.assertEqual(variants.get(alias), f'@@@LINK={target}')
                headings = (
                    head.split('<span class="buttons">', 1)[0]
                    for body in source_for(project).bodies(target)
                    for head in body.split('<span class="entryhead">')[1:]
                )
                self.assertTrue(any(f'<span class="orthvar">{orthvar}</span>' in head
                                    for head in headings))

    def test_suspect_f1_aliases_kept_as_listed_orthvars(self):
        # S-9–S-16 overturned on evidence: each alias word IS listed in the
        # target entry's headword variant list as an (also ...) orthvar, so
        # each IS a spelling variant under the "spelling variants only" rule.
        # The original review's plain-string search missed them because the
        # orthvar text carries hyphenation dots / stress marks, e.g.
        # 'ped‧i‧greed', 'dis‧con‧tent‧ment', 'whit‧en‧ing'.
        # Evidence (dictionary/entries/): pedigree adj. AmE orthvar
        # ped‧i‧greed (part-360.txt:1930); whitener (also whit‧en‧ing)
        # (part-553.txt:8254); discontent (also dis‧con‧tent‧ment)
        # (part-135.txt:13602); fanfic (also fan fiction or fanfiction)
        # (part-176.txt:2743); Blimp (also ˌColonel ˈBlimp) (part-044.txt:20712);
        # pleasure boat (also ˈpleasure ˌcraft) (part-372.txt:8626);
        # streetlight (also street‧lamp) (part-482.txt:12483);
        # teething troubles/pains/problems exponent (part-501.txt:17523).
        variant = {}
        for rec in (ROOT / 'dictionary/entries-links' / 'spelling_variant_links.txt').read_text(
                encoding='utf-8').split('</>\n'):
            if rec.strip():
                key, body = rec.split('\n', 1)
                variant[key.strip()] = body.strip()
        for alias in ('whitening', 'discontentment', 'fanfiction',
                      'pleasure craft', 'streetlamp',
                      'teething problems'):
            with self.subTest(alias=alias):
                self.assertTrue(alias in variant,
                                f'Listed orthvar alias missing from spelling_variant_links.txt: {alias!r}')
        cards = dict(auxiliary_records(ROOT / 'dictionary/entries-jumps/spelling_variants.txt'))
        for alias, href in (
            ('pedigreed', 'entry://pedigree#6504937708254a64972bf4d4ccdfcc9d_pedigree_2'),
            ('Colonel Blimp', 'entry://Blimp#6504937708254a64972bf4d4ccdfcc9d_blimp_1'),
        ):
            self.assertNotIn(alias, variant)
            self.assertIn(f'{href}"', cards.get(alias, ''))

    def test_class_f_branches_reachable(self):
        for branch in ('10-denier', '15-denier', '20-denier',
                       '12-bore', '16-bore', '20-bore',
                       'wide-bore', 'narrow-bore', 'fine-bore',
                       'two-storied', 'descendants'):
            with self.subTest(branch=branch):
                self.assertTrue(self._reachable(branch),
                                f'Class F branch still unreachable: {branch!r}')

    def test_class_d_duplicate_sound_like_refline_once(self):
        count = sum(
            1 for line in _refline_lines(self.cards)
            if 'sound_2_s3' in line and '>sound like<' in line
        )
        self.assertEqual(count, 1, f'sound like -> sound_2_s3 refline appears {count}x, want 1')

    def test_class_g_reflines_carry_a_def(self):
        # The refline itself (not just its card) must show a definition.
        cases = [
            ('stop at/outside/in', 'stop_1_s3'),
            ('stop for', 'stop_1_s3'),
            ('stop and do', 'stop_1_s3'),
            ('stop to do', 'stop_1_s3'),
            ('wipe on', 'wipe_1_s1'),
        ]
        for card_key, anchor in cases:
            with self.subTest(card=card_key):
                found = False
                for body in self.cards.get(card_key, []):
                    for line in body.splitlines():
                        if line.startswith('<div class="refline">') and anchor in line:
                            found = True
                            self.assertIn('class="def"', line,
                                          f'{card_key} refline at {anchor} still has no def')
                self.assertTrue(found, f'No {anchor} refline found under {card_key!r}')


if __name__ == '__main__':
    unittest.main()
