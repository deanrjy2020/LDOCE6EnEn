from pathlib import Path
from datetime import date
import contextlib
import hashlib
import io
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
    def test_test_suites_remove_only_empty_scratch_directory(self):
        for contents, result in ((False, 0), (True, 0), (True, 7)):
            with self.subTest(contents=contents, result=result), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                for rel in ('.venv/Scripts/python.exe', '.venv/bin/python'):
                    python = root / rel
                    python.parent.mkdir(parents=True, exist_ok=True)
                    python.touch()
                scratch = root / 'build/tests'
                scratch.mkdir(parents=True)
                if contents:
                    (scratch / 'diagnostic.txt').write_bytes(b'keep me')
                with patch.object(entry, 'ROOT', root), \
                     patch.object(entry.subprocess, 'call', return_value=result):
                    self.assertEqual(entry.run_tests(), result)
                self.assertEqual(scratch.exists(), contents)
                if contents:
                    self.assertEqual((scratch / 'diagnostic.txt').read_bytes(), b'keep me')

    def test_invalid_version_stops_even_with_explicit_output(self):
        with patch.object(sys, 'argv', ['run.py', '--build', '--output', 'build/new/Book.mdx']), \
             patch.object(entry, 'read_version', side_effect=ValueError('Invalid version.txt')), \
             patch.object(entry, 'run_tests') as tests:
            with self.assertRaises(SystemExit) as error:
                entry.main()
            self.assertEqual(error.exception.code, 2)
            tests.assert_not_called()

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

    def test_build_runs_tests_only_when_requested(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'dictionary/resources').mkdir(parents=True)
            for name in ('release_notes.txt', 'features.txt'):
                (root / name).touch()
            python = root / '.venv/bin/python'
            python.parent.mkdir(parents=True)
            python.touch()
            target = root / 'new.mdx'
            for options, executable, test_result, exit_code, expected in (
                (['--build'], python, 7, 0, ['build']),
                (['--build', '--update-md5'], python, 7, 0, ['build']),
                (['--test', '--build'], python, 0, 0, ['test', 'build']),
                (['--build', '--test', '--update-md5'], python, 0, 0, ['test', 'build']),
                (['--test', '--build', '--update-md5'], python, 7, 7, ['test']),
                (['--build'], python.with_name('missing-python'), 0, 1, []),
            ):
                with self.subTest(options=options, exit_code=exit_code), \
                     contextlib.redirect_stderr(io.StringIO()) as error:
                    steps = []

                    def run_tests():
                        steps.append('test')
                        return test_result

                    def build(command, **kwargs):
                        steps.append('build')
                        self.assertEqual('--update-md5' in command, '--update-md5' in options)
                        return 0

                    argv = ['run.py', *options, '--no-reference', '--output', str(target)]
                    with patch.object(sys, 'argv', argv), patch.object(entry, 'ROOT', root), \
                         patch.object(entry, 'get_venv_python', return_value=executable), \
                         patch.object(entry, 'run_tests', side_effect=run_tests), \
                         patch.object(entry.subprocess, 'call', side_effect=build):
                        self.assertEqual(entry.main(), exit_code)
                    self.assertEqual(steps, expected)
                    if exit_code == 1:
                        self.assertIn('Environment missing.', error.getvalue())

    def test_test_only_preserves_test_result_without_building(self):
        with patch.object(sys, 'argv', ['run.py', '--test']), \
             patch.object(entry, 'run_tests', return_value=7) as tests, \
             patch.object(entry.subprocess, 'call') as call:
            self.assertEqual(entry.main(), 7)
            tests.assert_called_once_with()
            call.assert_not_called()

    def test_update_md5_requires_build(self):
        with patch.object(sys, 'argv', ['run.py', '--test', '--update-md5']), \
             patch.object(entry, 'run_tests') as tests, \
             contextlib.redirect_stderr(io.StringIO()) as error:
            with self.assertRaises(SystemExit) as result:
                entry.main()
            self.assertEqual(result.exception.code, 2)
            self.assertIn('--update-md5 requires --build', error.getvalue())
            tests.assert_not_called()

    def test_default_output_uses_the_name_entries_hardcode(self):
        with patch.object(entry, 'read_version', return_value=date(2026, 11, 10)):
            path=entry.get_default_build_output()
        self.assertEqual(path,ROOT/'build/LDOCE6EnEn_v2026.11.10/LDOCE6EnEn.mdx')
        self.assertEqual(path.with_suffix('.txt').name,'LDOCE6EnEn.txt')

    def test_default_build_version_is_read_each_time_and_zero_padded(self):
        with patch.object(entry, 'read_version', side_effect=[date(2026, 1, 2), date(2026, 1, 3)]):
            self.assertEqual(entry.get_default_build_output().parent.name, 'LDOCE6EnEn_v2026.01.02')
            self.assertEqual(entry.get_default_build_output().parent.name, 'LDOCE6EnEn_v2026.01.03')

    def test_success_prints_md5_for_every_final_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); source=root/'source.txt'; project=root/'dictionary'
            source.write_bytes(RECORD)
            split_dictionary(source,project)
            resources=root/'resources'
            (resources/'nested').mkdir(parents=True)
            (resources/'nested'/'a.css').write_bytes(BINARY)
            target=root/'out'/'Book.mdx'
            target.parent.mkdir()
            (target.parent/'Book.mdd').write_bytes(b'existing resource archive')
            output=io.StringIO()
            def pack(txt, archive, reference):
                archive.write_bytes(b'mdx')
            with contextlib.redirect_stdout(output):
                build_dictionary(project,target,None,pack_runner=pack,resources=resources)
            files=sorted(p for p in target.parent.rglob('*') if p.is_file())
            expected=[]
            for path in files:
                display=path.resolve().as_posix()
                if path.drive.endswith(':'):
                    display='/'+path.drive[0].lower()+display[2:]
                expected.append(hashlib.md5(path.read_bytes()).hexdigest()+' *'+display)
            self.assertEqual(output.getvalue().splitlines()[-len(expected):], expected)

    def test_failed_pack_does_not_print_checksums(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); source=root/'source.txt'; project=root/'dictionary'
            source.write_bytes(RECORD)
            split_dictionary(source,project)
            with patch('build_dictionary.print_md5s') as report:
                with self.assertRaisesRegex(RuntimeError, 'pack failed'):
                    build_dictionary(project,root/'new.mdx',None,
                                     pack_runner=lambda *args: (_ for _ in ()).throw(RuntimeError('pack failed')))
                report.assert_not_called()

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
