"""Transient Windows PermissionError on rename/replace must be retried."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import fsutil
from fsutil import move_with_retry, md5_digest


class MoveWithRetryTests(unittest.TestCase):
    def check_retries_then_succeeds(self, method, **options):
        real = getattr(Path, method)
        calls = []

        def flaky(path, target):
            calls.append(path)
            if len(calls) <= 2:
                raise PermissionError(5, 'Access is denied')
            return real(path, target)

        with tempfile.TemporaryDirectory() as temp:
            source, target = Path(temp) / 'a', Path(temp) / 'b'
            source.write_bytes(b'x')
            with patch.object(Path, method, autospec=True, side_effect=flaky):
                with patch.object(fsutil.time, 'sleep'):
                    move_with_retry(source, target, **options)
            self.assertEqual(len(calls), 3)
            self.assertEqual(target.read_bytes(), b'x')
            self.assertFalse(source.exists())

    def test_rename_retries_then_succeeds(self):
        self.check_retries_then_succeeds('rename')

    def test_replace_retries_then_succeeds(self):
        self.check_retries_then_succeeds('replace', replace=True)

    def test_persistent_permission_error_is_raised(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / 'a'
            source.write_bytes(b'x')
            error = PermissionError(5, 'Access is denied')
            with patch.object(Path, 'rename', autospec=True, side_effect=error) as call:
                with patch.object(fsutil.time, 'sleep'):
                    with self.assertRaises(PermissionError):
                        move_with_retry(source, Path(temp) / 'b', attempts=4)
            self.assertEqual(call.call_count, 4)

    def test_md5_digest_matches_expected_hash(self):
        import io
        import hashlib
        data = b'The quick brown fox jumps over the lazy dog'
        expected = hashlib.md5(data).hexdigest()
        self.assertEqual(md5_digest(io.BytesIO(data)), expected)

    def test_md5_digest_fallback_without_file_digest(self):
        import io
        import hashlib
        data = b'The quick brown fox jumps over the lazy dog'
        expected = hashlib.md5(data).hexdigest()
        if hasattr(hashlib, 'file_digest'):
            with patch.object(hashlib, 'file_digest', new=None):
                self.assertEqual(md5_digest(io.BytesIO(data)), expected)
        else:
            self.assertEqual(md5_digest(io.BytesIO(data)), expected)


if __name__ == '__main__':
    unittest.main()
