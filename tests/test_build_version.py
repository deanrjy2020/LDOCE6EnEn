from datetime import date
import io
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch
import zlib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
from build_version import read_version
from reference_mdx import apply_creation_date, read_header, version_date_header


def header(creation_date):
    text = f'<Dictionary CreationDate="{creation_date}" Title="Keep me" Encrypted="0"/>\r\n\0'
    data = text.encode('utf-16-le')
    return struct.pack('>I', len(data)) + data + struct.pack('<I', zlib.adler32(data) & 0xffffffff)


class BuildVersionTests(unittest.TestCase):
    def test_version_file_is_read_and_reloaded(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'version.txt'
            path.write_text('2001.02.03\n')
            self.assertEqual(read_version(path), date(2001, 2, 3))
            path.write_text('2004.02.29\n')
            self.assertEqual(read_version(path), date(2004, 2, 29))

    def test_missing_malformed_and_impossible_versions_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'version.txt'
            with self.assertRaisesRegex(ValueError, 'Invalid version.txt'):
                read_version(path)
            for value in ('', '2026.2.03', '2026-02-03', '2026.02.29', '2026.13.01', 'v2026.11.10'):
                path.write_text(value)
                with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'Invalid version.txt'):
                    read_version(path)

    def test_header_changes_only_creation_date_and_validates_checksum(self):
        original = header('2026-11-10')
        updated, value = version_date_header(original, date(2001, 2, 3))
        self.assertEqual(value, '2001-2-3')
        self.assertEqual(updated, header('2001-2-3'))
        self.assertEqual(read_header(io.BytesIO(updated))[1]['Title'], 'Keep me')

    def test_no_reference_dates_produce_identical_bytes_for_one_version(self):
        with tempfile.TemporaryDirectory() as temp:
            archives = [Path(temp)/'one.mdx', Path(temp)/'two.mdx']
            payload = bytes(range(256))
            for path, day in zip(archives, ('2026-11-10', '2027-1-1')):
                path.write_bytes(header(day)+payload)
                apply_creation_date(path, date(2001, 2, 3))
            self.assertEqual(archives[0].read_bytes(), header('2001-2-3')+payload)
            self.assertEqual(archives[0].read_bytes(), archives[1].read_bytes())

    def test_default_header_date_comes_from_version_file(self):
        with patch('reference_mdx.read_version', return_value=date(2001, 2, 3)):
            updated, value = version_date_header(header('2026-11-10'))
        self.assertEqual(updated, header('2001-2-3'))
