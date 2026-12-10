from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
from build_checksums import verify_md5
from build_dictionary import _format_build_git_info, build_dictionary
from dictionary_tools import split_dictionary


class ChecksumTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.snapshot = self.root/'md5.txt'
        self.values = {'Book.mdx': 'a'*32, 'nested/style.css': 'b'*32}

    def test_explicit_update_then_compare(self):
        verify_md5(self.values, self.snapshot, update=True)
        self.assertEqual(self.snapshot.read_bytes(),
                         b'a'*32+b' *Book.mdx\n'+b'b'*32+b' *nested/style.css\n')
        verify_md5(dict(reversed(list(self.values.items()))), self.snapshot)
        changed = {**self.values, 'Book.mdx': 'c'*32}
        verify_md5(changed, self.snapshot, update=True)
        verify_md5(changed, self.snapshot)

    def test_missing_snapshot_requires_explicit_update(self):
        with self.assertRaisesRegex(ValueError, 'md5.txt missing'):
            verify_md5(self.values, self.snapshot)
        self.assertFalse(self.snapshot.exists())

    def test_changed_missing_and_extra_files_fail_without_updating(self):
        verify_md5(self.values, self.snapshot, update=True)
        original = self.snapshot.read_bytes()
        for actual in ({**self.values, 'Book.mdx': 'c'*32},
                       {'Book.mdx': 'a'*32}, {**self.values, 'extra.jpg': 'd'*32}):
            with self.subTest(actual=actual), self.assertRaisesRegex(ValueError, 'MD5 mismatch'):
                verify_md5(actual, self.snapshot)
            self.assertEqual(self.snapshot.read_bytes(), original)

    def test_invalid_duplicate_and_empty_snapshot_fail(self):
        for content in ('', 'invalid\n', ('a'*32+' *Book.mdx\n')*2):
            self.snapshot.write_text(content)
            with self.subTest(content=content), self.assertRaises(ValueError):
                verify_md5(self.values, self.snapshot)

    def test_failed_snapshot_publish_preserves_previous_file(self):
        verify_md5(self.values, self.snapshot, update=True)
        original = self.snapshot.read_bytes()
        with patch('build_checksums.move_with_retry', side_effect=OSError('locked')):
            with self.assertRaises(OSError):
                verify_md5({'Book.mdx': 'e'*32}, self.snapshot, update=True)
        self.assertEqual(self.snapshot.read_bytes(), original)
        self.assertEqual(list(self.root.iterdir()), [self.snapshot])

    def test_build_accept_compare_and_mismatch_across_output_directories(self):
        source=self.root/'source.txt'; project=self.root/'dictionary'
        source.write_bytes(b'apple\r\n<p>body</p>\r\n</>\r\n')
        split_dictionary(source, project)
        def pack(txt, target, reference):
            target.write_bytes(b'packed bytes')
        build_dictionary(project, self.root/'v1'/'Book.mdx', None, pack_runner=pack,
                         md5_file=self.snapshot, update_md5=True)
        original = self.snapshot.read_bytes()
        build_dictionary(project, self.root/'v2'/'Book.mdx', None, pack_runner=pack,
                         md5_file=self.snapshot)
        self.assertEqual(self.snapshot.read_bytes(), original)
        with self.assertRaisesRegex(ValueError, 'MD5 mismatch'):
            build_dictionary(project, self.root/'v3'/'Book.mdx', None,
                             pack_runner=lambda txt, target, reference: target.write_bytes(b'changed'),
                             md5_file=self.snapshot)
        self.assertEqual(self.snapshot.read_bytes(), original)

    def test_failed_pack_cannot_update_snapshot(self):
        source=self.root/'source.txt'; project=self.root/'dictionary'
        source.write_bytes(b'apple\n<p>body</p>\n</>\n')
        split_dictionary(source, project)
        verify_md5(self.values, self.snapshot, update=True)
        original = self.snapshot.read_bytes()
        def fail(*args):
            raise RuntimeError('pack failed')
        with self.assertRaises(RuntimeError):
            build_dictionary(project, self.root/'out'/'Book.mdx', None,
                             pack_runner=fail, md5_file=self.snapshot, update_md5=True)
        self.assertEqual(self.snapshot.read_bytes(), original)

    def test_output_md5_appends_git_commit_and_diff_info(self):
        source = self.root / 'source.txt'
        project = self.root / 'dictionary'
        source.write_bytes(b'apple\n<p>body</p>\n</>\n')
        split_dictionary(source, project)
        def pack(txt, target, reference):
            target.write_bytes(b'packed bytes')
        with patch('build_dictionary._run_git', side_effect=['abc1234 Test commit', '']):
            build_dictionary(project, self.root / 'v1' / 'Book.mdx', None, pack_runner=pack,
                             md5_file=self.snapshot, update_md5=True)
        out_md5 = (self.root / 'v1' / 'md5.txt').read_text(encoding='utf-8')
        self.assertIn('abc1234 Test commit', out_md5)
        self.assertIn('Clean (no uncommitted changes).', out_md5)
        self.assertNotIn('Build info', self.snapshot.read_text(encoding='utf-8'))

        dirty = (
            ' tools/build_dictionary.py | 10 ++++++++++\n'
            ' 1 file changed, 10 insertions(+)'
        )
        with patch('build_dictionary._run_git', side_effect=['abc1234 Test commit', dirty]):
            info = _format_build_git_info(self.root)
        self.assertIn('abc1234 Test commit', info)
        self.assertIn('tools/build_dictionary.py | 10 ++++++++++', info)
