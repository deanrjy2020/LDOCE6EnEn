"""Regression tests for lossless dictionary storage and guarded edits."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


WORKSPACE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WORKSPACE / "tools"))

import fsutil
from dictionary_tools import (
    DictionaryError,
    check_dictionary,
    lookup_records,
    merge_dictionary,
    split_dictionary,
)


SAMPLE = (
    b'expose\r\n'
    b'<span class="sense"><span class="def">  expose &amp; explain  </span>'
    b' <span class="example">He <i>can</i> explain.</span></span>\r\n'
    b'</>\r\n'
    b'expose\n'
    b'<span class="hwd">expos\xc3\xa9</span><span class="def">An account.</span>\r\n'
    b'</>\n'
    b'20/20 vision\r\n'
    b'<span class="def">Vision.</span><a href="sound://test.mp3">Listen</a>\n'
    b'</>'
)


class DictionaryToolsTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.source = self.root / 'original.txt'
        self.project = self.root / 'dictionary'
        self.output = self.root / 'merged.txt'

    def test_split_retries_transient_windows_rename_lock(self):
        real = Path.rename
        calls = []
        def flaky(path, target):
            calls.append(path)
            if len(calls) <= 2:
                raise PermissionError(5, 'Access is denied')
            return real(path, target)
        self.source.write_bytes(SAMPLE)
        with patch.object(Path, 'rename', autospec=True, side_effect=flaky):
            with patch.object(fsutil.time, 'sleep'):
                split_dictionary(self.source, self.project)
        # Windows scanners may add real retries after the two injected failures.
        self.assertGreaterEqual(len(calls), 3)
        self.assertTrue((self.project / 'manifest.json').is_file())
        self.assertEqual([p.name for p in self.root.iterdir() if p.name.startswith('.dict-split-')], [])

    def create_project(self, content=SAMPLE, target_bytes=2097152):
        self.source.write_bytes(content)
        split_dictionary(self.source, self.project, target_bytes=target_bytes)
        return self.manifest()

    def manifest(self):
        return json.loads((self.project / 'manifest.json').read_text(encoding='utf-8'))

    def write_manifest(self, manifest):
        (self.project / 'manifest.json').write_text(
            json.dumps(manifest, ensure_ascii=True, indent=2), encoding='utf-8'
        )

    def shards(self):
        return [self.project / chunk['file'] for chunk in self.manifest()['chunks']]

    def records(self):
        return [record for chunk in self.manifest()['chunks'] for record in chunk['records']]

    def replace_once(self, before, after):
        matches = 0
        for shard in self.shards():
            content = shard.read_bytes()
            matches += content.count(before)
            if before in content:
                shard.write_bytes(content.replace(before, after))
        self.assertEqual(matches, 1, 'The fixture must identify exactly one occurrence.')

    def assert_merge_rejected(self, pristine=False):
        with self.assertRaises(DictionaryError):
            merge_dictionary(self.project, self.output, pristine=pristine)
        self.assertFalse(self.output.exists(), 'A failed merge must not publish an output.')

    def test_explicit_removal_preserves_ids_and_baseline_scope(self):
        original = b'a\nA\n</>\nb\nB\n</>\nc\nC\n</>'
        for deleted in range(3):
            with self.subTest(deleted=deleted), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                source = root / 'source.txt'
                project = root / 'project'
                source.write_bytes(original)
                split_dictionary(source, project)
                path = project / 'manifest.json'
                manifest = json.loads(path.read_text())
                removed = manifest['chunks'][0]['records'].pop(deleted)
                manifest['removed_records'] = [removed]
                path.write_text(json.dumps(manifest), encoding='utf-8')
                shard = project / manifest['chunks'][0]['file']
                blocks = shard.read_bytes().split(b'</>\n')[:-1]
                blocks.pop(deleted)
                shard.write_bytes(b''.join(block + b'</>\n' for block in blocks))
                output = root / 'merged.txt'
                merge_dictionary(project, output)
                raw_blocks = [b'a\nA\n</>\n', b'b\nB\n</>\n', b'c\nC\n</>']
                raw_blocks.pop(deleted)
                self.assertEqual(output.read_bytes(), b''.join(raw_blocks))
                self.assertEqual(lookup_records(project, removed['key']), [])
                with self.assertRaisesRegex(DictionaryError, 'differs from imported baseline'):
                    merge_dictionary(project, root / 'pristine.txt', pristine=True)
                for baseline in (None, source):
                    with self.assertRaisesRegex(DictionaryError, 'removal outside allowed scope'):
                        check_dictionary(project, baseline)
                    report = check_dictionary(project, baseline, {removed['id']})
                    self.assertEqual(report['records'], 2)
                    self.assertEqual(report['changed_records'], [])
                    self.assertEqual(report['removed_records'], [{'id': removed['id'], 'key': removed['key']}])
                manifest['removed_records'][0]['sha256'] = '0' * 64
                path.write_text(json.dumps(manifest), encoding='utf-8')
                with self.assertRaisesRegex(DictionaryError, 'Removed record differs'):
                    check_dictionary(project, source, {removed['id']})

    def test_removed_records_do_not_allow_missing_duplicate_or_reordered_ids(self):
        manifest = self.create_project()
        removed = manifest['chunks'][0]['records'].pop(1)
        for tombstones in ([], [removed, removed], [manifest['chunks'][0]['records'][0]]):
            with self.subTest(tombstones=tombstones):
                manifest['removed_records'] = tombstones
                self.write_manifest(manifest)
                self.assert_merge_rejected()
        manifest['removed_records'] = [removed]
        manifest['chunks'][0]['records'].reverse()
        self.write_manifest(manifest)
        self.assert_merge_rejected()

    def test_roundtrip_preserves_exact_independent_fixture(self):
        self.create_project()
        merge_dictionary(self.project, self.output, pristine=True)
        self.assertEqual(self.output.read_bytes(), SAMPLE)
        self.assertEqual(self.source.read_bytes(), SAMPLE)

    def test_roundtrip_across_many_small_shards(self):
        self.create_project(target_bytes=1)
        self.assertEqual(len(self.shards()), 3)
        self.assertEqual([len(c['records']) for c in self.manifest()['chunks']], [1, 1, 1])
        merge_dictionary(self.project, self.output, pristine=True)
        self.assertEqual(self.output.read_bytes(), SAMPLE)

    def test_significant_spaces_tabs_and_inline_markup_are_preserved(self):
        original = (
            b'word\n'
            b'  <span class="def">A <i>small</i> word.</span>  '
            b'<span class="example">\tKeep  spaces\tand &nbsp; entities. </span>  \n'
            b'</>\n'
        )
        self.create_project(original)
        merge_dictionary(self.project, self.output, pristine=True)
        self.assertEqual(self.output.read_bytes(), original)

    def test_utf8_bom_unicode_and_windows_special_keys_roundtrip(self):
        original = (
            b'\xef\xbb\xbfA\r\n<span class="def">Capital.</span>\r\n</>\r\n'
            b'a\n<span class="def">Lower.</span>\n</>\n'
            b'CON\n<span class="def">Reserved name.</span>\n</>\n'
            b'2:1\n<span class="def">Ratio.</span>\n</>\n'
            b'caf\xc3\xa9\n<span class="def">\xe4\xb8\xad\xe6\x96\x87.</span>\n</>'
        )
        self.create_project(original, target_bytes=20)
        merge_dictionary(self.project, self.output, pristine=True)
        self.assertEqual(self.output.read_bytes(), original)

    def test_every_supported_line_ending_and_final_footer_combination(self):
        for key_end in (b'\n', b'\r\n'):
            for body_end in (b'\n', b'\r\n'):
                for footer_end in (b'\n', b'\r\n', b''):
                    with self.subTest(key_end=key_end, body_end=body_end, footer_end=footer_end):
                        suffix = f'{len(list(self.root.iterdir())):03d}'
                        source = self.root / f'source-{suffix}.txt'
                        project = self.root / f'project-{suffix}'
                        output = self.root / f'output-{suffix}.txt'
                        original = b'key' + key_end + b'<span>value</span>' + body_end + b'</>' + footer_end
                        source.write_bytes(original)
                        split_dictionary(source, project)
                        merge_dictionary(project, output, pristine=True)
                        self.assertEqual(output.read_bytes(), original)

    def test_literal_delimiter_within_body_does_not_end_record(self):
        original = b'key\n<span class="example">Use </> as a marker.</span>\n</>\n'
        self.create_project(original)
        merge_dictionary(self.project, self.output, pristine=True)
        self.assertEqual(self.output.read_bytes(), original)

    def test_body_starting_with_delimiter_and_markup_roundtrips(self):
        original = b'word\n</><span class="def">text</span>\n</>\n'
        self.create_project(original)
        merge_dictionary(self.project, self.output, pristine=True)
        self.assertEqual(self.output.read_bytes(), original)

    def test_duplicate_keys_have_distinct_stable_ids(self):
        self.create_project()
        records = self.records()
        self.assertEqual(records[0]['key'], records[1]['key'])
        self.assertNotEqual(records[0]['id'], records[1]['id'])
        self.assertEqual([record['id'] for record in records], ['r000001', 'r000002', 'r000003'])
        self.assertEqual(len(lookup_records(self.project, 'expose')), 2)

    def test_lookup_unknown_key_returns_empty_list(self):
        self.create_project()
        self.assertEqual(lookup_records(self.project, 'missing-key'), [])

    def test_record_is_never_split_even_if_larger_than_target(self):
        original = b'large\n<span>' + b'x' * 2000 + b'</span>\n</>\n'
        self.create_project(original, target_bytes=10)
        self.assertEqual(len(self.shards()), 1)
        self.assertEqual(len(self.records()), 1)
        merge_dictionary(self.project, self.output, pristine=True)
        self.assertEqual(self.output.read_bytes(), original)

    def test_greedy_threshold_uses_complete_original_records(self):
        first = b'one\n<span>1</span>\n</>\n'
        second = b'two\n<span>2</span>\n</>\n'
        third = b'three\n<span>3</span>\n</>\n'
        self.create_project(first + second + third, target_bytes=len(first) + len(second))
        self.assertEqual([len(c['records']) for c in self.manifest()['chunks']], [2, 1])

    def test_empty_input_is_rejected_without_publishing_directory(self):
        self.source.write_bytes(b'')
        with self.assertRaises(DictionaryError):
            split_dictionary(self.source, self.project)
        self.assertFalse(self.project.exists())

    def test_nonpositive_target_is_rejected(self):
        self.source.write_bytes(SAMPLE)
        for target in (0, -1):
            with self.subTest(target=target):
                with self.assertRaises(DictionaryError):
                    split_dictionary(self.source, self.project, target_bytes=target)
                self.assertFalse(self.project.exists())

    def test_malformed_input_is_rejected_without_publishing_directory(self):
        bad_inputs = {
            'key_only': b'key\n',
            'missing_footer': b'key\n<span>value</span>\n',
            'wrong_footer': b'key\n<span>value</span>\n</bad>\n',
            'footer_with_spaces': b'key\n<span>value</span>\n </> \n',
            'empty_key': b'\n<span>value</span>\n</>\n',
            'empty_body': b'key\n\n</>\n',
            'multiline_body': b'key\n<span>\nvalue</span>\n</>\n',
            'bad_utf8_key': b'\xff\n<span>value</span>\n</>\n',
            'bad_utf8_body': b'key\n<span>\xff</span>\n</>\n',
            'trailing_garbage': SAMPLE + b'garbage\n',
        }
        for name, original in bad_inputs.items():
            with self.subTest(name=name):
                source = self.root / f'{name}.txt'
                project = self.root / name
                source.write_bytes(original)
                with self.assertRaises(DictionaryError):
                    split_dictionary(source, project)
                self.assertFalse(project.exists())
                self.assertEqual(source.read_bytes(), original)

    def test_split_does_not_overwrite_existing_directory(self):
        self.source.write_bytes(SAMPLE)
        self.project.mkdir()
        sentinel = self.project / 'keep.txt'
        sentinel.write_bytes(b'keep')
        with self.assertRaises(DictionaryError):
            split_dictionary(self.source, self.project)
        self.assertEqual(sentinel.read_bytes(), b'keep')
        self.assertEqual([p.name for p in self.project.iterdir()], ['keep.txt'])

    def test_merge_does_not_overwrite_existing_output(self):
        self.create_project()
        self.output.write_bytes(b'keep')
        with self.assertRaises(DictionaryError):
            merge_dictionary(self.project, self.output)
        self.assertEqual(self.output.read_bytes(), b'keep')

    def test_merge_cannot_overwrite_original_input(self):
        self.create_project()
        with self.assertRaises(DictionaryError):
            merge_dictionary(self.project, self.source)
        self.assertEqual(self.source.read_bytes(), SAMPLE)

    def test_merge_cannot_overwrite_shard(self):
        self.create_project()
        shard = self.shards()[0]
        original = shard.read_bytes()
        with self.assertRaises(DictionaryError):
            merge_dictionary(self.project, shard)
        self.assertEqual(shard.read_bytes(), original)

    def test_missing_shard_is_rejected(self):
        self.create_project(target_bytes=1)
        self.shards()[1].unlink()
        self.assert_merge_rejected()

    def test_extra_shard_is_rejected(self):
        self.create_project()
        (self.project / 'entries' / 'unexpected.txt').write_bytes(b'key\nvalue\n</>\n')
        self.assert_merge_rejected()

    def test_manifest_path_traversal_is_rejected(self):
        self.create_project()
        manifest = self.manifest()
        manifest['chunks'][0]['file'] = '../original.txt'
        self.write_manifest(manifest)
        self.assert_merge_rejected()
        self.assertEqual(self.source.read_bytes(), SAMPLE)

    def test_manifest_absolute_path_is_rejected(self):
        self.create_project()
        manifest = self.manifest()
        manifest['chunks'][0]['file'] = str(self.source.resolve())
        self.write_manifest(manifest)
        self.assert_merge_rejected()

    def test_unknown_manifest_version_is_rejected(self):
        self.create_project()
        manifest = self.manifest()
        manifest['version'] = 999
        self.write_manifest(manifest)
        self.assert_merge_rejected()

    def test_duplicate_manifest_record_id_is_rejected(self):
        self.create_project()
        manifest = self.manifest()
        records = manifest['chunks'][0]['records']
        records[1]['id'] = records[0]['id']
        self.write_manifest(manifest)
        self.assert_merge_rejected()

    def test_modified_key_is_rejected(self):
        self.create_project()
        self.replace_once(b'20/20 vision\n', b'changed key\n')
        self.assert_merge_rejected()

    def test_added_record_is_rejected(self):
        self.create_project()
        shard = self.shards()[-1]
        shard.write_bytes(shard.read_bytes() + b'added\n<span>extra</span>\n</>\n')
        self.assert_merge_rejected()

    def test_deleted_record_is_rejected(self):
        self.create_project(target_bytes=1)
        self.shards()[1].write_bytes(b'')
        self.assert_merge_rejected()

    def test_reordering_unique_keys_is_rejected(self):
        original = b'one\n<span>1</span>\n</>\ntwo\n<span>2</span>\n</>\n'
        self.create_project(original)
        self.shards()[0].write_bytes(b'two\n<span>2</span>\n</>\none\n<span>1</span>\n</>\n')
        self.assert_merge_rejected()

    def test_source_crlf_conversion_is_rejected(self):
        self.create_project()
        shard = self.shards()[0]
        shard.write_bytes(shard.read_bytes().replace(b'\n', b'\r\n'))
        self.assert_merge_rejected()

    def test_missing_footer_in_source_shard_is_rejected(self):
        self.create_project()
        shard = self.shards()[-1]
        content = shard.read_bytes()
        self.assertTrue(content.endswith(b'</>\n'))
        shard.write_bytes(content[:-4])
        self.assert_merge_rejected()

    def test_invalid_utf8_in_edited_body_is_rejected(self):
        self.create_project()
        self.replace_once(b'Vision.', b'\xff')
        self.assert_merge_rejected()

    def test_body_that_joins_to_record_separator_is_rejected(self):
        self.create_project(b'word\n<span>text</span>\n</>\n')
        self.shards()[0].write_bytes(b'word\n</\n>\n</>\n')
        self.assert_merge_rejected()

    def test_pristine_merge_rejects_any_body_change(self):
        self.create_project()
        self.replace_once(b'Vision.', b'Clear vision.')
        self.assert_merge_rejected(pristine=True)

    def test_normal_merge_preserves_intentional_edit_exactly(self):
        self.create_project()
        self.replace_once(b'Vision.', b'Clear vision.')
        merge_dictionary(self.project, self.output)
        self.assertEqual(self.output.read_bytes(), SAMPLE.replace(b'Vision.', b'Clear vision.'))

    def test_unchanged_dictionary_passes_scope_check(self):
        self.create_project()
        check_dictionary(self.project)
        check_dictionary(self.project, baseline_path=self.source)

    def test_additional_source_line_wrap_preserves_body_bytes(self):
        self.create_project()
        self.replace_once(b'He <i>can</i> explain.', b'He <i>can</i>\n explain.')
        check_dictionary(self.project)
        merge_dictionary(self.project, self.output, pristine=True)
        self.assertEqual(self.output.read_bytes(), SAMPLE)

    def test_changed_record_requires_explicit_allow_id(self):
        self.create_project()
        self.replace_once(b'Vision.', b'Clear vision.')
        with self.assertRaises(DictionaryError):
            check_dictionary(self.project)
        check_dictionary(self.project, allowed_ids={'r000003'})
        check_dictionary(self.project, baseline_path=self.source, allowed_ids={'r000003'})

    def test_unrelated_change_is_rejected_even_with_one_allowed_record(self):
        self.create_project()
        self.replace_once(b'Vision.', b'Clear vision.')
        self.replace_once(b'An account.', b'An incorrect replacement.')
        with self.assertRaises(DictionaryError):
            check_dictionary(self.project, allowed_ids={'r000003'})
        with self.assertRaises(DictionaryError):
            check_dictionary(self.project, baseline_path=self.source, allowed_ids={'r000003'})

    def test_duplicate_key_allowance_does_not_allow_other_record(self):
        self.create_project()
        self.replace_once(b'An account.', b'A report.')
        with self.assertRaises(DictionaryError):
            check_dictionary(self.project, allowed_ids={'r000001'})
        check_dictionary(self.project, allowed_ids={'r000002'})

    def test_allowed_record_still_rejects_new_unclosed_span(self):
        self.create_project(b'word\n<span class="def">Meaning.</span>\n</>\n')
        self.replace_once(b'Meaning.</span>', b'Meaning.')
        with self.assertRaisesRegex(DictionaryError, 'new HTML diagnostic'):
            check_dictionary(self.project, baseline_path=self.source, allowed_ids={'r000001'})

    def test_existing_broken_markup_allows_text_correction(self):
        self.create_project(b'word\n<span class="def">Mispelled text.\n</>\n')
        self.replace_once(b'Mispelled text.', b'Misspelled text.')
        check_dictionary(self.project, baseline_path=self.source, allowed_ids={'r000001'})
        merge_dictionary(self.project, self.output)
        self.assertEqual(
            self.output.read_bytes(), b'word\n<span class="def">Misspelled text.\n</>\n'
        )

    def test_allowed_record_still_rejects_new_missing_local_anchor(self):
        original = (
            b'word\n<a href="entry://#sense1">Go</a>'
            b'<a name="sense1"></a><span class="def">Meaning.</span>\n</>\n'
        )
        self.create_project(original)
        self.replace_once(b'entry://#sense1', b'entry://#missing')
        with self.assertRaisesRegex(DictionaryError, 'missing-local-anchor'):
            check_dictionary(self.project, baseline_path=self.source, allowed_ids={'r000001'})

    def test_allowed_record_still_rejects_eol_metadata_change(self):
        self.create_project(b'word\r\n<span class="def">Meaning.</span>\r\n</>\r\n')
        manifest = self.manifest()
        manifest['chunks'][0]['records'][0]['eol'][1] = '\n'
        self.write_manifest(manifest)
        with self.assertRaises(DictionaryError):
            check_dictionary(self.project, baseline_path=self.source, allowed_ids={'r000001'})

    def test_unknown_allow_id_is_rejected(self):
        self.create_project()
        with self.assertRaises(DictionaryError):
            check_dictionary(self.project, allowed_ids={'r999999'})

    def test_explicit_baseline_is_previous_version_not_import_snapshot(self):
        self.create_project()
        self.replace_once(b'Vision.', b'Clear vision.')
        previous = self.root / 'previous.txt'
        previous.write_bytes(SAMPLE.replace(b'Vision.', b'Clear vision.'))
        check_dictionary(self.project, baseline_path=previous)
        self.replace_once(b'An account.', b'A report.')
        check_dictionary(self.project, baseline_path=previous, allowed_ids={'r000002'})
        with self.assertRaises(DictionaryError):
            check_dictionary(self.project, allowed_ids={'r000002'})

    def test_baseline_count_and_key_mismatch_are_rejected(self):
        self.create_project()
        cases = {
            'key': SAMPLE.replace(b'20/20 vision\r\n', b'other\r\n'),
            'extra': SAMPLE + b'\nextra\nvalue\n</>\n',
            'missing': b'expose\r\n<span>Only one.</span>\r\n</>\r\n',
        }
        for name, content in cases.items():
            with self.subTest(name=name):
                baseline = self.root / f'baseline-{name}.txt'
                baseline.write_bytes(content)
                with self.assertRaises(DictionaryError):
                    check_dictionary(
                        self.project, baseline_path=baseline,
                        allowed_ids={'r000001', 'r000002', 'r000003'}
                    )

    def test_cli_invalid_input_returns_failure(self):
        self.source.write_bytes(b'bad\n')
        result = subprocess.run(
            [sys.executable, str(WORKSPACE / 'tools/dictionary_tools.py'), 'split',
             str(self.source), str(self.project)],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ERROR:", result.stderr)
        self.assertNotIn("can't open file", result.stderr)
        self.assertFalse(self.project.exists())

    def test_cli_scope_failure_returns_failure(self):
        self.create_project()
        self.replace_once(b'Vision.', b'Clear vision.')
        result = subprocess.run(
            [sys.executable, str(WORKSPACE / 'tools/dictionary_tools.py'), 'check', str(self.project)],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ERROR:", result.stderr)
        self.assertNotIn("can't open file", result.stderr)


if __name__ == '__main__':
    unittest.main()
