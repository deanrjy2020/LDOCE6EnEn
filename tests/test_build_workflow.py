from pathlib import Path
import importlib.util
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from dictionary_tools import split_dictionary
from build_dictionary import build_dictionary
spec=importlib.util.spec_from_file_location('build_entry',ROOT/'run.py')
entry=importlib.util.module_from_spec(spec)
spec.loader.exec_module(entry)

CRLF=bytes([13,10])
RECORD=b'apple'+CRLF+b'<div>x</div>'+CRLF+b'</>'
BINARY=b'css'+CRLF+bytes([0,255,7])

class BuildWorkflowTests(unittest.TestCase):
    def test_missing_reference_stops_before_tests_or_pack(self):
        with patch.object(sys,'argv',['run.py','--build']), patch.object(entry,'get_default_reference',return_value=None), patch.object(entry,'run_tests') as tests:
            with self.assertRaises(SystemExit) as error:
                entry.main()
            self.assertEqual(error.exception.code,2)
            tests.assert_not_called()

    def test_current_shards_are_merged_without_an_old_txt(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); source=root/'import.txt'; project=root/'dictionary'
            source.write_bytes(b'apple\r\n<div>old</div>\r\n</>')
            split_dictionary(source,project)
            source.unlink()
            shard=project/'entries/part-001.txt'
            shard.write_bytes(shard.read_bytes().replace(b'old',b'new'))
            target=root/'new.mdx'; calls=[]
            def pack(txt, output, reference):
                calls.append(txt.read_bytes())
                self.assertEqual(calls[-1],b'apple\r\n<div>new</div>\r\n</>')
                output.write_bytes(b'test output')
            build_dictionary(project,target,None,pack_runner=pack)
            self.assertEqual(len(calls),1)
            self.assertEqual((root/'new.txt').read_bytes(),b'apple\r\n<div>new</div>\r\n</>')
            with self.assertRaisesRegex(ValueError,'overwrite'):
                build_dictionary(project,target,None,pack_runner=pack)

    def test_existing_txt_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); source=root/'import.txt'; project=root/'dictionary'
            source.write_bytes(b'apple\r\n<div>old</div>\r\n</>')
            split_dictionary(source,project)
            (root/'new.txt').write_bytes(b'keep me')
            with self.assertRaisesRegex(ValueError,'overwrite'):
                build_dictionary(project,root/'new.mdx',None,pack_runner=lambda *a: None)
            self.assertEqual((root/'new.txt').read_bytes(),b'keep me')

    def test_failed_tests_stop_build(self):
        with tempfile.TemporaryDirectory() as temp:
            target=Path(temp)/'new.mdx'
            with patch.object(sys,'argv',['run.py','--build','--no-reference','--output',str(target)]), patch.object(entry,'run_tests',return_value=7), patch.object(entry.subprocess,'call') as call:
                self.assertEqual(entry.main(),7)
                call.assert_not_called()
            self.assertFalse(target.exists())

    def test_default_output_uses_the_name_entries_hardcode(self):
        path=entry.DEFAULT_BUILD_OUTPUT
        self.assertEqual(path,ROOT/'build/LDOCE6EnEn/LDOCE6EnEn.mdx')
        self.assertEqual(path.with_suffix('.txt').name,'LDOCE6EnEn.txt')

    def test_resources_are_copied_next_to_the_mdx_with_the_names_entries_use(self):
        shard=(ROOT/'dictionary/entries/part-001.txt').read_text(encoding='utf-8')
        names=sorted(p.name for p in (ROOT/'dictionary/resources').iterdir())
        for name in ('LDOCE6EnEn.css','LDOCE6EnEn.js'):
            self.assertIn(name,names)
            self.assertIn(name,shard)
        self.assertIn('LDOCE6EnEn.jpg',names)
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); source=root/'import.txt'; project=root/'dictionary'; resources=root/'res'
            source.write_bytes(RECORD)
            split_dictionary(source,project)
            (resources/'img').mkdir(parents=True)
            (resources/'a.css').write_bytes(BINARY)
            (resources/'img'/'b.png').write_bytes(BINARY[::-1])
            target=root/'out'/'Book.mdx'
            def pack(txt, output, reference):
                output.write_bytes(b'mdx')
            build_dictionary(project,target,None,pack_runner=pack,resources=resources)
            self.assertEqual((root/'out'/'a.css').read_bytes(),BINARY)
            self.assertEqual((root/'out'/'img'/'b.png').read_bytes(),BINARY[::-1])

    def test_missing_or_existing_resource_stops_before_merge(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); source=root/'import.txt'; project=root/'dictionary'; resources=root/'res'
            source.write_bytes(RECORD)
            split_dictionary(source,project)
            with self.assertRaisesRegex(ValueError,'Missing resource'):
                build_dictionary(project,root/'out'/'Book.mdx',None,pack_runner=lambda *a: None,resources=resources)
            resources.mkdir()
            (resources/'a.css').write_bytes(b'new')
            (root/'out').mkdir()
            (root/'out'/'a.css').write_bytes(b'keep')
            with self.assertRaisesRegex(ValueError,'overwrite'):
                build_dictionary(project,root/'out'/'Book.mdx',None,pack_runner=lambda *a: None,resources=resources)
            self.assertEqual((root/'out'/'a.css').read_bytes(),b'keep')
            self.assertFalse((root/'out'/'Book.txt').exists())

    def test_identical_resources_from_an_earlier_build_in_the_same_folder_are_fine(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); source=root/'import.txt'; project=root/'dictionary'; resources=root/'res'
            source.write_bytes(RECORD)
            split_dictionary(source,project)
            resources.mkdir()
            (resources/'a.css').write_bytes(BINARY)
            def pack(txt, output, reference):
                output.write_bytes(b'mdx')
            build_dictionary(project,root/'out'/'one.mdx',None,pack_runner=pack,resources=resources)
            build_dictionary(project,root/'out'/'two.mdx',None,pack_runner=pack,resources=resources)
            self.assertEqual((root/'out'/'a.css').read_bytes(),BINARY)
            self.assertTrue((root/'out'/'two.mdx').is_file())

    def test_missing_resource_directory_stops_the_build_before_tests(self):
        with patch.object(sys,'argv',['run.py','--build','--no-reference']), patch.object(entry,'ROOT',ROOT/'no-such-root'), patch.object(entry,'run_tests') as tests:
            with self.assertRaises(SystemExit) as error:
                entry.main()
            self.assertEqual(error.exception.code,2)
            tests.assert_not_called()

    def test_all_shards_use_deployed_resource_names(self):
        import json
        manifest = json.loads((ROOT/'dictionary/manifest.json').read_text(encoding='utf-8'))
        for chunk in manifest['chunks']:
            body = (ROOT/'dictionary'/chunk['file']).read_bytes()
            for suffix in (b'.css', b'.js'):
                name = b'LDOCE6EnEn' + suffix
                self.assertTrue((ROOT/'dictionary/resources'/name.decode()).is_file())
                self.assertEqual(body.count(name), len(chunk['records']), chunk['file'])
            self.assertNotIn(b'LongmanDictionaryOfContemporaryEnglish6thEnEn', body)
