"""Checks for the read-only content test fixture."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tests import test_dictionary_content as content
from dictionary_tools import split_dictionary
from content_test_source import ContentSource


class ContentSourceTests(unittest.TestCase):
    def test_new_fixture_reads_edits_and_preserves_duplicates_across_shards(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'input.txt'
            source.write_bytes(b'\xef\xbb\xbfApple\n <b>A</b>  &amp; \n</>\n'
                               b'apple\nsecond\n</>\n')
            project = root / 'dictionary'
            split_dictionary(source, project, target_bytes=1)
            first = ContentSource(project)
            self.assertEqual(first.bodies('APPLE'), [' <b>A</b>  &amp; ', 'second'])
            shard = project / 'entries/part-002.txt'
            shard.write_bytes(shard.read_bytes().replace(b'second', b'changed'))
            fresh = ContentSource(project)
            self.assertEqual(fresh.bodies('apple'), [' <b>A</b>  &amp; ', 'changed'])

    def test_queries_share_manifest_and_shard_reads(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'input.txt'
            source.write_bytes(b'apple\n<p>  A &amp; B </p>\n</>\n'
                               b'pear\nsecond\n</>\n'
                               b'Apple\nthird\n</>\n')
            project = root / 'dictionary'
            split_dictionary(source, project)
            reads = []
            original = Path.read_text

            def read(path, *args, **kwargs):
                reads.append(path)
                return original(path, *args, **kwargs)

            with patch.object(content, 'PROJECT', project), patch.object(Path, 'read_text', read):
                first = content.bodies('APPLE')
                self.assertEqual(first, ['<p>  A &amp; B </p>', 'third'])
                first.clear()
                self.assertEqual(content.bodies('pear'), ['second'])
                self.assertEqual(content.bodies('apple'), ['<p>  A &amp; B </p>', 'third'])
                self.assertEqual(content.bodies('missing'), [])
            self.assertEqual(reads.count(project / 'manifest.json'), 1)
            self.assertEqual(reads.count(project / 'entries/part-001.txt'), 1)


if __name__ == '__main__':
    unittest.main()
