from pathlib import Path
import json
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT / 'tools'))
from dictionary_tools import split_dictionary
from build_dictionary import build_dictionary
from content_test_source import source_for
from generate_lexical_units import PLACEHOLDER_RE, to_canonical_key
from lookup_keys import auxiliary_records

class VariantsLookupTests(unittest.TestCase):
    def setUp(self):
        self.variants_path = ROOT / 'dictionary/entries-links/spelling_variant_links.txt'
        self.manifest_path = ROOT / 'dictionary/manifest.json'
        with open(self.manifest_path, 'r', encoding='utf-8') as f:
            manifest = json.load(f)
        self.all_keys = {r['key'] for c in manifest['chunks'] for r in c['records']}

    def parse_variants(self):
        self.assertTrue(self.variants_path.is_file(), 'spelling_variant_links.txt must exist')
        mapping = {}
        with open(self.variants_path, 'r', encoding='utf-8') as f:
            text = f.read()
        lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
        self.assertEqual(len(lines) % 3, 0, 'Every record must have exactly 3 lines')
        for i in range(0, len(lines), 3):
            key = lines[i]
            link = lines[i + 1]
            footer = lines[i + 2]
            self.assertEqual(footer, '</>', f'Expected </> on line {i + 3}')
            self.assertTrue(link.startswith('@@@LINK='), f'Expected @@@LINK: {link}')
            target = link[len('@@@LINK='):].strip()
            self.assertNotIn(key, mapping, f'Duplicate variant key: {key}')
            mapping[key] = target
        return mapping

    def test_known_required_variants(self):
        mapping = self.parse_variants()
        expected = {
            'theater': 'theatre',
            'judgement': 'judgment',
            'judgemental': 'judgmental',
            'breathalyse': 'breathalyze',
            'psychoanalyse': 'psychoanalyze',
            'blank check': 'blank cheque',
            'labor camp': 'labour camp',
            'façade': 'facade',
            'aluminum': 'aluminium',
            'immobilise': 'immobilize',
            '800 line': '800 number',
            'toll-free number': '800 number',
            "Brewer's Dictionary of Phrase and Fable": "Brewer's",
            'misbehavior': 'misbehaviour',
            'the Olympics': 'Olympic Games',
        }
        for var, tgt in expected.items():
            self.assertIn(var, mapping, f'Missing expected variant: {var}')
            self.assertEqual(mapping[var], tgt, f'Mismatched target for {var}')
        from lookup_keys import lookup_key
        self.assertEqual(lookup_key('cell phone'), lookup_key('cellphone'))
        self.assertIn('cellphone', self.all_keys)
        self.assertNotIn('cell phone', mapping)

    def test_ladybug_opens_the_insect_entry(self):
        project = self.manifest_path.parent
        cards = dict(auxiliary_records(project / 'entries-jumps/spelling_variants.txt'))
        anchor = '6504937708254a64972bf4d4ccdfcc9d_ladybird'
        self.assertIn('ladybug', cards)
        self.assertIn(f'entry://ladybird#{anchor}"', cards['ladybug'])
        self.assertEqual(cards['ladybug'].count('<div class="refline">'), 1)
        trademark, insect = source_for(project).bodies('ladybird')
        self.assertIn(' trademark</span>', trademark)
        self.assertNotIn(f'name="{anchor}"', trademark)
        self.assertIn(f'name="{anchor}"', insect)
        self.assertIn('<span class="lexvar">la‧dy‧bug</span>', insect)

    def test_sense_geo_variants_open_the_sense(self):
        project = self.manifest_path.parent
        cards = dict(auxiliary_records(project / 'entries-jumps/spelling_variants.txt'))
        for key, host, anchor in (
            ('air out', 'air',
             '6504937708254a64972bf4d4ccdfcc9d_air_2_s3'),
            ('air out', 'air',
             '6504937708254a64972bf4d4ccdfcc9d_air_2_s4'),
            ('be of two minds', 'two',
             '6504937708254a64972bf4d4ccdfcc9d_two_s17'),
            ('coin purse', 'purse',
             '6504937708254a64972bf4d4ccdfcc9d_purse_1_s1'),
            ('studio flat', 'studio',
             '6504937708254a64972bf4d4ccdfcc9d_studio_s5'),
            ('studio apartment', 'studio',
             '6504937708254a64972bf4d4ccdfcc9d_studio_s5'),
        ):
            self.assertIn(key, cards)
            self.assertIn(f'entry://{host}#{anchor}"', cards[key])
            bodies = source_for(project).bodies(host)
            self.assertTrue(any(f'name="{anchor}"' in b for b in bodies),
                            f'anchor {anchor} missing from {host} body')
        self.assertNotIn('air something out', cards)
        self.assertNotIn('be of two minds (about something)', cards)

    def test_variants_open_their_homograph_blocks(self):
        project = self.manifest_path.parent
        cards = dict(auxiliary_records(project / 'entries-jumps/spelling_variants.txt'))
        redirects = self.parse_variants()
        for alias, target, block, field in (
            ('fur up', 'fur', 'fur_2', '<span class="lexvar"> fur up</span>'),
            ('auction off', 'auction', 'auction_2', '<span class="lexvar"> auction off</span>'),
            ('résumé', 'resume', 'resume_2', '<span class="orthvar">résumé</span>'),
            ('louver', 'louvre', 'louvre', '<span class="orthvar">louver</span>'),
        ):
            with self.subTest(alias=alias):
                anchor = f'6504937708254a64972bf4d4ccdfcc9d_{block}'
                self.assertNotIn(alias, redirects)
                self.assertIn(f'entry://{target}#{anchor}"', cards.get(alias, ''))
                heads = [
                    body.split(f'name="{anchor}"', 1)[1].split('<span class="buttons">', 1)[0]
                    for body in source_for(project).bodies(target)
                    if f'name="{anchor}"' in body
                ]
                self.assertTrue(any(field in head for head in heads))

        self.assertEqual(redirects.get('ax'), 'axe')

    def test_feature_one_uses_normalized_placeholder_keys(self):
        project = self.manifest_path.parent
        cards = dict(auxiliary_records(project / 'entries-jumps/spelling_variants.txt'))
        redirects = self.parse_variants()
        for key in cards.keys() | redirects.keys():
            if PLACEHOLDER_RE.search(key):
                self.assertEqual(key, to_canonical_key(key))

        self.assertIn('entry://model#', cards.get('model after', ''))
        self.assertIn('model yourself after somebody', cards['model after'])
        self.assertIn('entry://rub#', cards.get('rub elbows with', ''))
        self.assertEqual(redirects.get('rub elbows'), 'rub elbows with')

        modal = 'entry://have#6504937708254a64972bf4d4ccdfcc9d_LDOCE6_have_3'
        collisions = dict(auxiliary_records(project / 'entries-jumps/lookup_collisions.txt'))
        lexical_cards = dict(auxiliary_records(project / 'entries-jumps/lexical_units.txt'))
        lexical_links = dict(auxiliary_records(project / 'entries-links/lexical_unit_links.txt'))
        self.assertIn(modal, collisions['have to do'])
        self.assertIn(modal, lexical_cards['have to'])
        self.assertEqual(lexical_links['have got to do'], '@@@LINK=have to')

    def test_lexical_variant_collisions_preserve_both_destinations(self):
        project = self.manifest_path.parent
        variants = dict(auxiliary_records(project / 'entries-jumps/spelling_variants.txt'))
        collocations = dict(auxiliary_records(project / 'entries-jumps/collocations.txt'))
        self.assertIn('public transportation', collocations)
        self.assertIn('entry://public#', collocations['public transportation'])
        self.assertIn('public transportation', variants)
        self.assertIn('entry://public transport#', variants['public transportation'])

        self.assertIn('measuring cup', variants)
        cup = variants['measuring cup']
        self.assertIn('entry://measuring jug#', cup)
        for line in collocations['measuring jug/cup/tape'].splitlines():
            if line.startswith('<div class="refline">'):
                self.assertIn(line, cup)
        links = dict(auxiliary_records(project / 'entries-links/collocation_links.txt'))
        self.assertNotIn('measuring cup', links)

        self.assertIn('the Met', variants)
        self.assertIn('entry://Metropolitan Museum of Art#', variants['the Met'])
        self.assertIn('entry://Metropolitan Opera#', variants['the Met'])

    def test_all_targets_exist_in_manifest(self):
        mapping = self.parse_variants()
        # fool about -> fool around targets the F2 jump card, not a
        # manifest entry (strict-features batch, early-0178).
        jump_keys = set()
        for path in (ROOT / 'dictionary/entries-jumps').glob('*.txt'):
            for rec in path.read_text(encoding='utf-8').split('</>\n'):
                if rec.strip():
                    jump_keys.add(rec.split('\n', 1)[0].strip())
        missing = [f"{v} -> {t}" for v, t in mapping.items()
                   if t not in self.all_keys and t not in jump_keys]
        self.assertEqual(missing, [],
                         'All variant targets must exist in manifest or jump cards')

    def test_no_variant_key_conflicts_with_manifest_keys(self):
        mapping = self.parse_variants()
        conflicts = [v for v in mapping if v in self.all_keys]
        self.assertEqual(conflicts, [], 'Variant keys must not conflict with manifest keys')

    def test_no_redirect_cycles(self):
        mapping = self.parse_variants()
        cycles = [v for v, t in mapping.items() if t in mapping]
        self.assertEqual(cycles, [], 'Variants must not redirect to another variant')

    def test_build_dictionary_appends_entries_links(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / 'import.txt'
            project = root / 'dictionary'
            source.write_bytes(b'apple\r\n<div>apple body</div>\r\n</>')
            split_dictionary(source, project)
            source.unlink()

            links_dir = project / 'entries-links'
            links_dir.mkdir(parents=True)
            (links_dir / 'spelling_variant_links.txt').write_bytes(b'apfel\n@@@LINK=apple\n</>\n')

            target = root / 'test.mdx'
            calls = []
            def pack(txt, output, reference):
                calls.append(txt.read_bytes())
                output.write_bytes(b'dummy mdx')

            build_dictionary(project, target, None, pack_runner=pack)
            self.assertEqual(len(calls), 1)
            merged_bytes = calls[0]
            self.assertIn(b'apple\r\n<div>apple body</div>\r\n</>', merged_bytes)
            self.assertIn(b'apfel\n@@@LINK=apple\n</>\n', merged_bytes)
            self.assertTrue(merged_bytes.endswith(b'apfel\n@@@LINK=apple\n</>\n'))

    def test_no_cross_file_link_conflicts_casefold(self):
        from collections import defaultdict
        all_keys_cf = {k.casefold() for k in self.all_keys}
        jump_cf = set()
        for path in sorted((ROOT / 'dictionary/entries-jumps').glob('*.txt')):
            for rec in path.read_text(encoding='utf-8').split('</>\n'):
                if rec.strip():
                    jump_cf.add(rec.split('\n', 1)[0].strip().casefold())

        seen_links = defaultdict(list)
        targets = []
        for path in sorted((ROOT / 'dictionary/entries-links').glob('*.txt')):
            for rec in path.read_text(encoding='utf-8').split('</>\n'):
                if not rec.strip():
                    continue
                key, body = rec.split('\n', 1)
                key = key.strip()
                target = body.replace('@@@LINK=', '').strip()
                seen_links[key.casefold()].append((path.name, key))
                targets.append((path.name, key, target))

        dup_links = {k: v for k, v in seen_links.items() if len(v) > 1}
        self.assertEqual(dup_links, {}, f'Casefold duplicate @@@LINK= keys: {dup_links}')
        vs_manifest = [v for k, v in seen_links.items() if k in all_keys_cf]
        self.assertEqual(vs_manifest, [], f'@@@LINK= conflicts with manifest: {vs_manifest}')
        vs_jump = [v for k, v in seen_links.items() if k in jump_cf]
        self.assertEqual(vs_jump, [], f'@@@LINK= conflicts with entries-jumps: {vs_jump}')
        valid_targets_cf = all_keys_cf | jump_cf
        dead = [(fn, k, t) for fn, k, t in targets if t.casefold() not in valid_targets_cf]
        self.assertEqual(dead, [], f'Dead @@@LINK= targets: {dead}')

    def test_merge_jump_files_case_insensitive(self):
        from build_dictionary import _merge_jump_files
        with tempfile.TemporaryDirectory() as temp:
            jumps_dir = Path(temp) / 'entries-jumps'
            jumps_dir.mkdir()
            (jumps_dir / 'a.txt').write_text(
                'The Man\n'
                '<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css"><div class="entry"><div class="phrvbref">\n'
                '<div class="refline">line1</div>\n'
                '</div></div>\n'
                '</>\n',
                encoding='utf-8',
            )
            (jumps_dir / 'b.txt').write_text(
                'the man\n'
                '<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css"><div class="entry"><div class="phrvbref">\n'
                '<div class="refline">line2</div>\n'
                '</div></div>\n'
                '</>\n',
                encoding='utf-8',
            )
            merged = _merge_jump_files(jumps_dir).decode('utf-8')
            self.assertEqual(merged.count('</>\n'), 1)
            self.assertIn('<div class="refline">line1</div>', merged)
            self.assertIn('<div class="refline">line2</div>', merged)

if __name__ == '__main__':
    unittest.main()
