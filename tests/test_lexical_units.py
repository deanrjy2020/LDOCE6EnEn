import json
from pathlib import Path
import re
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

import build_dictionary as bd
import generate_lexical_units as glu


class LexicalUnitsGeneratorTests(unittest.TestCase):
    def test_have_to_yourself_keeps_the_required_reflexive(self):
        for raw, expected in (
            ('have something (all) to yourself', 'have all to yourself'),
            ('have (got) something/somebody (all) to yourself', 'have got all to yourself'),
        ):
            with self.subTest(raw=raw):
                key = glu.to_canonical_key(raw)
                seed = glu.normalize_without_placeholders(raw)
                self.assertEqual(key, expected)
                aliases = glu.generate_aliases(key, seed)
                self.assertIn('have to yourself', aliases)
                self.assertTrue(all(alias.endswith(' to yourself') for alias in aliases))

    def test_power_and_leave_keep_the_required_person(self):
        for raw, expected, required in (
            ("be in somebody's power", "be in somebody's power", "somebody's"),
            ("be in/within somebody's power (to do something)",
             "be in/within somebody's power to do", "somebody's"),
            ('leave it to somebody (to do something)', 'leave it to somebody to do', 'somebody'),
            ('leave it (up) to somebody to do something',
             'leave it up to somebody to do', 'somebody'),
        ):
            with self.subTest(raw=raw):
                key = glu.to_canonical_key(raw)
                self.assertEqual(key, expected)
                aliases = glu.generate_aliases(key, glu.normalize_without_placeholders(raw))
                self.assertTrue(all(required in alias or required.replace('somebody', 'sb') in alias
                                    for alias in aliases))

    def test_optional_slash_aliases_have_no_parentheses(self):
        self.assertEqual(
            set(glu.generate_aliases('at full tilt/pelt', '(at) full tilt/pelt')),
            {'at full tilt', 'at full pelt', 'full tilt', 'full pelt'},
        )

    def test_recipient_before_infinitive_is_preserved(self):
        for verb, recipient in (
            ('owe it to', 'somebody'), ('owe it to', 'yourself'),
            ('appeal to', 'somebody'), ('beckon (to)', 'somebody'),
            ('it occurs to', 'somebody'), ('look to', 'somebody'),
            ('motion to', 'somebody'), ('sign to', 'somebody'),
            ('signal (to)', 'somebody'),
        ):
            raw = f'{verb} {recipient} to do something'
            with self.subTest(raw=raw):
                seed = glu.normalize_without_placeholders(raw)
                key = glu.to_canonical_key(raw)
                self.assertEqual(key, glu.strip_key_parentheses(f'{verb} {recipient} to do'))
                aliases = glu.generate_aliases(key, seed)
                self.assertTrue(all(recipient in alias.split() or 'sb' in alias.split()
                                    for alias in aliases))
                if '(to)' in verb:
                    self.assertIn(f'{verb.split()[0]} somebody to do', aliases)

    def test_slash_expansion_does_not_repeat_branch_words(self):
        for raw, expected in (
            ('all eyes are on/watching/fixed on',
             {'all eyes are on', 'all eyes are watching', 'all eyes are fixed on'}),
            ('calculate how much/how many', {'calculate how much', 'calculate how many'}),
            ('all-inclusive/fully inclusive', {'all-inclusive', 'fully inclusive'}),
            ('battery-powered/nuclear-powered/mains powered',
             {'battery-powered', 'nuclear-powered', 'mains powered'}),
            ('ex-wife/former wife', {'ex-wife', 'former wife'}),
            ('half-full/three-quarters full', {'half-full', 'three-quarters full'}),
            ('well-ventilated/poorly ventilated', {'well-ventilated', 'poorly ventilated'}),
            ("sorry/I'm sorry", {'sorry', "I'm sorry"}),
            ("tough/that's tough", {'tough', "that's tough"}),
            ('Yours truly/Yours', {'Yours truly', 'Yours'}),
        ):
            with self.subTest(raw=raw):
                self.assertEqual(set(glu.generate_aliases(raw, raw)), expected)

    def test_audited_slash_branches_keep_literal_words(self):
        for raw, canonical, aliases in (
            ("what's the matter?/something's the matter/nothing's the matter etc",
             "what's the matter/something's the matter/nothing's the matter",
             {"something's the matter", "nothing's the matter"}),
            ('find it in your heart/yourself to do something',
             'find it in your heart to do', {'find it in yourself to do'}),
            ('leave a lot/something/much to be desired', 'leave a lot/something/much to be desired',
             {'leave something to be desired', 'leave much to be desired'}),
            ('5 percent (5%)/10 percent (10%) etc', '5 percent/5%/10 percent/10%',
             {'5 percent', '10 percent', '5%', '10%'}),
            ('know (something/nothing etc) about something', 'know nothing about',
             {'know about', 'know something about'}),
            ('anything/something/nothing special', 'anything/something/nothing special',
             {'something special'}),
        ):
            with self.subTest(raw=raw):
                self.assertEqual(glu.to_canonical_key(raw), canonical)
                self.assertTrue(aliases <= set(
                    glu.generate_aliases(canonical, glu.normalize_without_placeholders(raw))))

    def test_strip_arrow_and_placeholders(self):
        self.assertEqual(glu.to_canonical_key('let (something ↔) loose'), 'let loose')
        self.assertEqual(
            glu.to_canonical_key('pawn somebody/something ↔ off as something'),
            'pawn off as',
        )
        self.assertEqual(glu.to_canonical_key('fit something/somebody ↔ in'), 'fit in')
        self.assertEqual(glu.to_canonical_key('take account of something'), 'take account of')
        self.assertEqual(glu.to_canonical_key('Psychology 101/Economics 101 etc'), 'Psychology 101/Economics 101')

    def test_explain_retains_the_recipient_when_to_is_present(self):
        raw = 'explain (to somebody) why/how/what etc'
        key = glu.to_canonical_key(raw)
        self.assertEqual(key, 'explain to somebody why/how/what')
        aliases = set(glu.generate_aliases(key, glu.normalize_without_placeholders(raw)))
        for word in ('why', 'how', 'what'):
            self.assertTrue({f'explain {word}', f'explain to somebody {word}',
                             f'explain to sb {word}'} <= aliases)
            self.assertNotIn(f'explain to {word}', aliases)

    def test_no_amount_retains_the_required_object_of_of(self):
        raw = 'no amount of something can/will etc do something'
        key = glu.to_canonical_key(raw)
        self.assertEqual(key, 'no amount of something can/will do')
        aliases = set(glu.generate_aliases(key, glu.normalize_without_placeholders(raw)))
        self.assertIn('no amount of something will do', aliases)
        self.assertNotIn('no amount of will do', aliases)

    def test_keep_unstripped_when_fewer_than_two_words_remain(self):
        self.assertEqual(glu.to_canonical_key('abase yourself'), 'abase yourself')
        self.assertEqual(glu.to_canonical_key('20-odd/30-odd etc'), '20-odd/30-odd')
        self.assertEqual(glu.to_canonical_key("somebody's chances"), "somebody's chances")
        self.assertEqual(glu.to_canonical_key('... or something'), 'or something')
        self.assertEqual(glu.to_canonical_key('do something'), 'do something')

    def test_possessive_contraction_not_broken_by_placeholder_strip(self):
        # Possessive placeholders like something's/sb's/sth's must be stripped cleanly
        self.assertEqual(glu.to_canonical_key("wring something's neck"), 'wring neck')
        self.assertEqual(glu.to_canonical_key("in somebody's/something's wake"), 'in wake')
        self.assertEqual(glu.to_canonical_key("somebody's/something's claim to fame"), 'claim to fame')
        # When < 2 words remain after stripping something's, keep original
        self.assertEqual(glu.to_canonical_key("somebody's/something's day"), "somebody's/something's day")
        # Never produce broken "'s the matter"
        raw = "what's the matter?/something's the matter/nothing's the matter etc"
        canonical = glu.to_canonical_key(raw)
        aliases = glu.generate_aliases(canonical, canonical)
        self.assertNotIn("'s the matter", aliases)
        self.assertIn("what's the matter", aliases)

    def test_slash_segment_fully_placeholder_stripped(self):
        # When stripping a placeholder-only slash-segment leaves fewer than 2 words,
        # keep the placeholder in the canonical key and expand all variants as aliases.
        self.assertEqual(glu.to_canonical_key("the/somebody's Saviour"), "the/somebody's Saviour")
        self.assertEqual(
            glu.generate_aliases("the/somebody's Saviour", "the/somebody's Saviour"),
            ["sb's Saviour", "somebody's Saviour", 'the Saviour'],
        )
        self.assertEqual(glu.to_canonical_key("the/somebody's unconscious"), "the/somebody's unconscious")
        self.assertEqual(
            glu.generate_aliases("the/somebody's unconscious", "the/somebody's unconscious"),
            ["sb's unconscious", "somebody's unconscious", 'the unconscious'],
        )
        # "fall flat on your/something's face" → "fall flat on your/face" (both segs non-empty)
        result = glu.to_canonical_key("fall flat on your/something's face")
        self.assertNotIn("something's", result)
        self.assertIn('fall flat on', result)

    def test_double_slash_collapsed(self):
        # Bug 2: stripping a middle slash-segment must not leave double slashes.
        # "a lot/something/not much etc to be said for doing something"
        raw = 'a lot/something/not much etc to be said for doing something'
        canonical = glu.to_canonical_key(raw)
        self.assertNotIn('//', canonical)
        self.assertIn('a lot', canonical)
        self.assertIn('not much', canonical)

    def test_hyphenated_word_something_not_stripped(self):
        # Bug 3: "thirty-something" and "forty-something" must not be stripped
        # (the "something" is part of the word, preceded by a hyphen).
        self.assertEqual(
            glu.to_canonical_key('be thirty-something/forty-something etc'),
            'be thirty-something/forty-something',
        )
        # Standalone "something" should still be stripped normally
        self.assertEqual(glu.to_canonical_key('take account of something'), 'take account of')

    def test_strip_exclamation_and_question_marks(self):
        self.assertEqual(glu.to_canonical_key('Rather!'), 'Rather')
        self.assertEqual(glu.to_canonical_key('What price fame/glory ...?'), 'What price fame/glory')
        self.assertEqual(glu.to_canonical_key('do you want to bet?/wanna bet?'), 'do you want to bet/wanna bet')

    def test_sb_sth_and_single_token_slash_aliases(self):
        self.assertEqual(
            glu.generate_aliases('or something', 'or something'),
            ['or sth'],
        )
        self.assertEqual(
            glu.generate_aliases('do something', 'do something'),
            ['do sth'],
        )
        self.assertEqual(
            glu.generate_aliases("somebody's chances", "somebody's chances"),
            ["sb's chances"],
        )
        self.assertEqual(
            glu.generate_aliases('20-odd/30-odd', '20-odd/30-odd'),
            ['20-odd', '30-odd'],
        )

    def test_parentheses_stripped_from_canonical_key(self):
        self.assertEqual(glu.to_canonical_key('(all/only) too true'), 'all/only too true')
        self.assertEqual(glu.to_canonical_key('(at) full tilt/pelt'), 'at full tilt/pelt')

    def test_generate_aliases_balanced_and_accurate(self):
        seed = glu.normalize_without_placeholders('(all/only) too true')
        can = glu.to_canonical_key('(all/only) too true')
        self.assertEqual(
            glu.generate_aliases(can, seed),
            ['all too true', 'only too true', 'too true'],
        )

        seed_damned = glu.normalize_without_placeholders("(I'll be/I'm) damned if")
        can_damned = glu.to_canonical_key("(I'll be/I'm) damned if")
        aliases_damned = glu.generate_aliases(can_damned, seed_damned)
        self.assertIn("I'm damned if", aliases_damned)
        self.assertIn('damned if', aliases_damned)
        for a in aliases_damned:
            self.assertEqual(a.count('('), a.count(')'), f'Unbalanced parens in {a!r}')

        self.assertEqual(
            glu.generate_aliases(
                'accept responsibility/blame for',
                'accept responsibility/blame for',
            ),
            ['accept blame for', 'accept responsibility for'],
        )
        self.assertEqual(
            glu.generate_aliases('Psychology 101/Economics 101', 'Psychology 101/Economics 101'),
            ['Economics 101', 'Psychology 101'],
        )
        self.assertEqual(
            glu.generate_aliases('camping gear/equipment', 'camping gear/equipment'),
            ['camping equipment', 'camping gear'],
        )

    def test_full_phrase_slash_alternatives(self):
        # "a lot/something/not much etc to be said for (doing) something":
        # the slash separates two full phrases; the correct aliases are
        # "a lot to be said for ..." and "not much to be said for ...",
        # NOT garbled hybrids like "a lot much to be said for".
        # The generator currently produces wrong aliases for this pattern;
        # the links file is manually corrected.  This test verifies the
        # manually-fixed entries are present in the links output file.
        links_path = ROOT / 'dictionary' / 'entries-links' / 'lexical_unit_links.txt'
        if not links_path.exists():
            self.skipTest('lexical_unit_links.txt not generated yet')
        content = links_path.read_text(encoding='utf-8')
        target = 'a lot/not much to be said for doing'
        for alias in [
            'a lot to be said for',
            'a lot to be said for doing',
            'not much to be said for',
            'not much to be said for doing',
        ]:
            self.assertIn(
                f'{alias}\n@@@LINK={target}',
                content,
                f'Missing link: {alias!r} -> {target!r}',
            )
        # Garbled aliases must not appear
        for bad in ['a lot much to be said for', 'a not much to be said for']:
            self.assertNotIn(bad, content, f'Bad alias still present: {bad!r}')

    def test_currency_slash_mismatch_not_split(self):
        aliases = glu.generate_aliases('$100/50 cents a clip', '$100/50 cents a clip')
        self.assertNotIn('$100 cents a clip', aliases)

    def test_extract_trailing_labels_and_def(self):
        html_direct = (
            '<span class="geo"> American English</span>'
            '<span class="def"> a course that teaches</span><span class="neutral">: </span>'
        )
        labels, def_html = glu.extract_trailing_labels_and_def(html_direct, 0)
        self.assertEqual(labels, '<span class="geo"> American English</span>')
        self.assertEqual(def_html, '<span class="def"> a course that teaches</span>')

        html_subsense = (
            '<span class="registerlab"> informal</span>'
            '<span class="subsense"> <span class="sensenum">a)</span>'
            '<span class="def">to turn around</span></span>'
        )
        labels2, def_html2 = glu.extract_trailing_labels_and_def(html_subsense, 0)
        self.assertEqual(labels2, '<span class="registerlab"> informal</span>')
        self.assertEqual(def_html2, '<span class="def">to turn around</span>')

        html_multi_subsense = (
            '<span class="gram"> [plural]</span>'
            '<span class="subsense"> <span class="sensenum">a)</span><span class="def">testicles</span></span>'
            '<span class="subsense"> <span class="sensenum">b)</span><span class="def">courage</span></span>'
            '<span class="subsense"> <span class="sensenum">c)</span><span class="def">nonsense</span></span>'
        )
        labels3, def_html3 = glu.extract_trailing_labels_and_def(html_multi_subsense, 0)
        self.assertEqual(labels3, '<span class="gram"> [plural]</span>')
        self.assertIn('a)', def_html3)
        self.assertIn('testicles', def_html3)
        self.assertIn('b)', def_html3)
        self.assertIn('courage', def_html3)
        self.assertIn('c)', def_html3)
        self.assertIn('nonsense', def_html3)

        html_stray_paren = '<span class="geo"> AmE)</span><span class="def"> a tool</span>'
        labels4, def_html4 = glu.extract_trailing_labels_and_def(html_stray_paren, 0)
        self.assertEqual(labels4, '<span class="geo"> AmE</span>')
        self.assertEqual(def_html4, '<span class="def"> a tool</span>')

    def test_dedup_embedded_duplicate_anchors_prefers_owner_host(self):
        # Simulate looseness embedding loose's exact anchor, and doctrinal embedding doctrine's anchor
        entries = {
            'let loose': [
                {
                    'host': 'looseness',
                    'anchor': '6504937708254a64972bf4d4ccdfcc9d_loose_1_s10',
                    'canonical': 'let loose',
                    'seed_with_parens': 'let loose',
                    'raw_text': 'let (something ↔) loose',
                    'labels_html': '',
                    'def_html': '<span class="def"> to speak or behave</span>',
                },
                {
                    'host': 'loose',
                    'anchor': '6504937708254a64972bf4d4ccdfcc9d_loose_1_s10',
                    'canonical': 'let loose',
                    'seed_with_parens': 'let loose',
                    'raw_text': 'let (something ↔) loose',
                    'labels_html': '',
                    'def_html': '<span class="def"> to speak or behave</span>',
                },
            ],
        }
        existing = {'manifest': set(), 'pv_cards': set(), 'pv_links': set(), 'pv_links_map': {}, 'var_links': set()}
        cards, _, _ = glu.build_cards_and_links(entries, existing)
        self.assertEqual(cards['let loose'].count('class="refline"'), 1)
        self.assertIn('at </span><span class="refhwd">loose</span>', cards['let loose'])
        self.assertNotIn('looseness', cards['let loose'])

    def test_outside_phrvb_retains_its_canonical_card(self):
        entries = {
            'have against': [
                {
                    'host': 'against',
                    'anchor': '6504937708254a64972bf4d4ccdfcc9d_against_s15',
                    'canonical': 'have against',
                    'seed_with_parens': 'have against',
                    'raw_text': 'have something against somebody/something',
                    'labels_html': '',
                    'def_html': '<span class="def"> to dislike someone</span>',
                    'in_phrvb': False,
                },
            ],
        }
        existing = {
            'manifest': set(),
            'pv_cards': {'have got against'},
            'pv_links': {'have against'},
            'pv_links_map': {'have against': 'have got against'},
            'var_links': set(),
        }
        cards, links, _ = glu.build_cards_and_links(entries, existing)
        self.assertNotIn('have against', links)
        self.assertNotIn('have got against', cards)
        self.assertIn('<span class="refhwd">against</span>', cards['have against'])


class LexicalUnitsOutputTests(unittest.TestCase):
    def setUp(self):
        self.cards_path = ROOT / 'dictionary/entries-jumps/lexical_units.txt'
        self.links_path = ROOT / 'dictionary/entries-links/lexical_unit_links.txt'
        self.existing = glu.load_existing_keys(ROOT / 'dictionary')


    def _all_jump_keys(self):
        if getattr(self, '_jump_keys_cache', None) is None:
            keys = set()
            for path in (ROOT / 'dictionary/entries-jumps').glob('*.txt'):
                for rec in path.read_text(encoding='utf-8').split('</>\n'):
                    if rec.strip():
                        keys.add(rec.split('\n', 1)[0].strip())
            self._jump_keys_cache = keys
        return self._jump_keys_cache

    def _parse_cards(self):
        self.assertTrue(self.cards_path.is_file(), 'lexical_units.txt must exist')
        cards = {}
        for rec in self.cards_path.read_text(encoding='utf-8').split('</>\n'):
            if not rec.strip():
                continue
            key, body = rec.split('\n', 1)
            key = key.strip()
            self.assertNotIn(key, cards, f'Duplicate card key: {key}')
            cards[key] = body.strip()
        return cards

    def _parse_links(self):
        self.assertTrue(self.links_path.is_file(), 'lexical_unit_links.txt must exist')
        links = {}
        for rec in self.links_path.read_text(encoding='utf-8').split('</>\n'):
            if not rec.strip():
                continue
            key, body = rec.split('\n', 1)
            key = key.strip()
            body = body.strip()
            self.assertNotIn(key, links, f'Duplicate link key: {key}')
            self.assertTrue(body.startswith('@@@LINK='), f'Link record must start with @@@LINK=: {key}')
            links[key] = body[len('@@@LINK='):].strip()
        return links

    def test_card_and_link_counts(self):
        """Full-corpus generation must produce ~14,517 cards and ~10,582 links.
        These numbers come from the full run of generate_lexical_units.py and act
        as a regression guard so we notice if the generator silently starts
        producing more or fewer entries. The link total dropped from ~11,561
        when 979 redundant/fragment aliases were removed (truncated slash
        fragments and unexpanded slash keys)."""
        cards = self._parse_cards()
        links = self._parse_links()
        self.assertGreaterEqual(len(cards), 14000, 'Too few jump cards generated')
        self.assertLessEqual(len(cards), 15500, 'Unexpectedly many jump cards generated')
        self.assertGreaterEqual(len(links), 10000, 'Too few link redirects generated')
        self.assertLessEqual(len(links), 13000, 'Unexpectedly many link redirects generated')

    def test_no_parentheses_or_arrows_in_card_keys(self):
        cards = self._parse_cards()
        self.assertGreaterEqual(len(cards), 14000)
        for key in cards:
            self.assertNotIn('↔', key, f'Arrow found in card key: {key}')
            self.assertNotIn('(', key, f'Parenthesis found in card key: {key}')
            self.assertNotIn(')', key, f'Parenthesis found in card key: {key}')
            self.assertNotIn('!', key, f'Exclamation mark found in card key: {key}')
            self.assertNotIn('?', key, f'Question mark found in card key: {key}')

    def test_no_conflicts_and_valid_redirect_targets(self):
        cards = self._parse_cards()
        links = self._parse_links()
        forbidden_cards = self.existing['var_links']
        manifest_lower = {k.lower() for k in self.existing['manifest']}
        forbidden_links = (
            self.existing['manifest']
            | self.existing['pv_links']
            | self.existing['var_links']
            | self.existing['pv_cards']
        )
        for key in cards:
            self.assertNotIn(key, forbidden_cards, f'Card key conflicts with @@@LINK: {key}')
            self.assertFalse(any(seg.startswith("'") for seg in key.split('/')), f'Broken apostrophe in card key: {key}')
            self.assertIsNone(re.search(r"(?:^|\s|/)'s(?:\s|/|$)", key), f"Standalone 's in card key: {key}")
        for src, target in links.items():
            self.assertNotIn(src, forbidden_links, f'Link key conflicts with existing corpus: {src}')
            self.assertNotIn(src.lower(), manifest_lower, f'Link key case-insensitively conflicts with manifest: {src}')
            self.assertNotIn(src, cards, f'Link key conflicts with card key: {src}')
            # Targets may live in another jumps file (lookup_collisions,
            # propforms, ...) or the manifest; validate_redirects is the
            # global check.  Here we only require the target to exist.
            self.assertTrue(
                target in cards or target in self._all_jump_keys()
                or target.lower() in manifest_lower,
                f'Link target missing everywhere: {src} -> {target}')
            self.assertNotIn(target, links, f'Circular/chained link target: {src} -> {target}')
            self.assertEqual(src.count('('), src.count(')'), f'Unbalanced parens in link key: {src}')
            self.assertFalse(any(seg.startswith("'") for seg in src.split('/')), f'Broken apostrophe in link key: {src}')
            self.assertIsNone(re.search(r"(?:^|\s|/)'s(?:\s|/|$)", src), f"Standalone 's in link key: {src}")
            self.assertNotIn('!', src, f'Exclamation mark found in link key: {src}')
            self.assertNotIn('?', src, f'Question mark found in link key: {src}')

    def test_html_structure_of_jump_cards(self):
        cards = self._parse_cards()
        for key, body in list(cards.items())[:100]:
            self.assertIn('<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css">', body)
            self.assertIn('<div class="entry"><div class="phrvbref">', body)
            self.assertIn('<div class="refline">', body)
            self.assertNotIn('style=', body)
            self.assertIn('<span class="crossref">', body)
            self.assertIn('href="entry://', body)
            self.assertIn('<span class="lexunit">', body)
            self.assertIn('<span class="refhwd">', body)
            # Ensure def span is placed outside the <a> tag so nested links never occur
            for line in body.splitlines():
                if 'class="def"' in line and '</a>' in line:
                    self.assertLess(line.index('</a>'), line.index('class="def"'))

    def test_let_loose_and_20_odd_have_no_derivative_duplicates(self):
        cards = self._parse_cards()
        if 'let loose' in cards:
            self.assertEqual(cards['let loose'].count('class="refline"'), 2)
            self.assertIn('loose_1_s14"', cards['let loose'])
            self.assertIn('loose_1_s6"', cards['let loose'])
            self.assertIn('<span class="refhwd">loose</span>', cards['let loose'])
            self.assertNotIn('looseness', cards['let loose'])
        if '20-odd/30-odd' in cards:
            self.assertEqual(cards['20-odd/30-odd'].count('class="refline"'), 1)
            self.assertIn('<span class="refhwd">odd</span>', cards['20-odd/30-odd'])
            self.assertNotIn('oddness', cards['20-odd/30-odd'])
        if 'balls' in cards:
            self.assertIn('a)', cards['balls'])
            self.assertIn('b)', cards['balls'])
            self.assertIn('courage', cards['balls'])
            self.assertIn('c)', cards['balls'])
        if 'vise' in cards:
            self.assertIn('<span class="geo"> AmE</span>', cards['vise'])
            self.assertNotIn('AmE)', cards['vise'])

    def test_variant_merged_jump_cards_show_both_targets(self):
        cards = self._parse_cards()
        expected = {
            'across the board': ('across-the-board', 'board'),
            'for ever': ('forever', 'ever'),
            'out of the way': ('out-of-the-way', 'way'),
        }
        for key, (var_target, host) in expected.items():
            self.assertNotIn(key, self.existing['var_links'], f'{key} must be removed from spelling_variant_links.txt')
            if key in cards:
                self.assertEqual(cards[key].count('class="refline"'), 2, f'{key} must have 2 reflines')
                self.assertIn(f'href="entry://{var_target}"', cards[key])
                self.assertIn(f'<span class="refhwd">{host}</span>', cards[key])

    def test_merge_jump_files_combines_shared_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            jump_dir = Path(tmp)
            (jump_dir / 'phrasal_verbs.txt').write_text(
                'answer to\n'
                '<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css"><div class="entry"><div class="phrvbref">\n'
                '<div class="refline">pv-line</div>\n'
                '</div></div>\n</>\n',
                encoding='utf-8',
            )
            (jump_dir / 'lexical_units.txt').write_text(
                'answer to\n'
                '<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css"><div class="entry"><div class="phrvbref">\n'
                '<div class="refline">lu-line</div>\n'
                '</div></div>\n</>\n',
                encoding='utf-8',
            )
            merged_text = bd._merge_jump_files(jump_dir).decode('utf-8')
            records = [r for r in merged_text.split('</>\n') if r.strip()]
            self.assertEqual(len(records), 1)
            self.assertIn('<div class="refline">pv-line</div>', records[0])
            self.assertIn('<div class="refline">lu-line</div>', records[0])


if __name__ == '__main__':
    unittest.main()
