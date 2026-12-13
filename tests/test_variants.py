from pathlib import Path
import json
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT / 'tools'))
from dictionary_tools import split_dictionary
from build_dictionary import build_dictionary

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
            'résumé': 'resume',
        }
        for var, tgt in expected.items():
            self.assertIn(var, mapping, f'Missing expected variant: {var}')
            self.assertEqual(mapping[var], tgt, f'Mismatched target for {var}')
        from lookup_keys import lookup_key
        self.assertEqual(lookup_key('cell phone'), lookup_key('cellphone'))
        self.assertIn('cellphone', self.all_keys)
        self.assertNotIn('cell phone', mapping)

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
