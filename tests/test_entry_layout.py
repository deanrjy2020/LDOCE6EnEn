"""Integration checks for the public entry point and relocated tools."""
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class EntryLayoutTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name)
        self.source = self.work / '中文 source.txt'
        self.raw = b'first\r\n<div>telephone number</div>\r\n</>\r\nsecond\r\n<span>Other entry</span>\r\n</>'
        self.source.write_bytes(self.raw)
        self.project = self.work / 'dictionary'

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(ROOT / 'run.py'), *map(str, args)],
                              capture_output=True, text=True, encoding='utf-8',
                              env={**os.environ, 'PYTHONUTF8': '1'}, cwd=self.work)

    def import_source(self):
        result = subprocess.run([sys.executable, str(ROOT / 'tools/dictionary_tools.py'), 'split', str(self.source), str(self.project)],
                                capture_output=True, text=True, encoding='utf-8',
                                env={**os.environ, 'PYTHONUTF8': '1'}, cwd=self.work)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_public_split_merge_from_other_working_directory(self):
        self.import_source()
        output = self.work / 'merged.txt'
        sys.path.insert(0, str(ROOT / 'tools'))
        from dictionary_tools import merge_dictionary
        merge_dictionary(self.project, output, pristine=True)
        self.assertEqual(output.read_bytes(), self.raw)
        result = self.run_cli('lookup', self.project, 'first')
        self.assertEqual(json.loads(result.stdout)[0]['id'], 'r000001')
        self.assertRegex(result.stderr.strip(), r'^=== Total time: \d+\.\d{3} s ===$')

    def test_total_time_after_help_and_argument_error(self):
        for args, code in ((('--help',), 0), ((), 2)):
            with self.subTest(args=args):
                result = self.run_cli(*args)
                self.assertEqual(result.returncode, code)
                self.assertEqual(result.stderr.count('Total time:'), 1)
                self.assertRegex(result.stderr.splitlines()[-1], r'^=== Total time: \d+\.\d{3} s ===$')

    def test_logged_build_prints_total_time_once(self):
        (self.work / 'tools').mkdir()
        for name in ('run.py', 'tools/build_log.py', 'tools/build_version.py', 'version.txt'):
            shutil.copyfile(ROOT / name, self.work / name)
        env = {**os.environ, 'PYTHONUTF8': '1'}
        env.pop('LDOCE_LOGGED_BUILD', None)
        result = subprocess.run([sys.executable, 'run.py', '--test', '--build', '--help'],
                                capture_output=True, text=True, encoding='utf-8', env=env, cwd=self.work)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('usage:', result.stdout)
        self.assertNotIn('Total time:', result.stdout)
        self.assertRegex(result.stderr.strip(), r'^=== Total time: \d+\.\d{3} s ===$')

    def test_invalid_input_runs_tool_and_returns_its_diagnostic(self):
        self.source.write_bytes(b'bad\n')
        result = subprocess.run([sys.executable, str(ROOT / 'tools/dictionary_tools.py'), 'split', str(self.source), str(self.project)],
                                capture_output=True, text=True, encoding='utf-8',
                                env={**os.environ, 'PYTHONUTF8': '1'}, cwd=self.work)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('ERROR:', result.stderr)
        self.assertIn('r000001', result.stderr)
        self.assertNotIn("can't open file", result.stderr)

    def test_analyzer_uses_supplied_path_and_new_output(self):
        output = self.work / 'report.json'
        result = subprocess.run([sys.executable, str(ROOT / 'tools/analyze_dictionary.py'), '--file', str(self.source), '--output', str(output)],
                                capture_output=True, text=True, encoding='utf-8',
                                env={**os.environ, 'PYTHONUTF8': '1'}, cwd=self.work)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(output.read_text())['stats']['records'], 2)
        result = subprocess.run([sys.executable, str(ROOT / 'tools/analyze_dictionary.py'), '--file', str(self.source), '--output', str(output)],
                                capture_output=True, text=True, encoding='utf-8',
                                env={**os.environ, 'PYTHONUTF8': '1'}, cwd=self.work)
        self.assertNotEqual(result.returncode, 0)

    def test_removed_commands_are_rejected(self):
        for cmd in ('split', 'analyze', 'merge'):
            result = self.run_cli(cmd)
            self.assertNotEqual(result.returncode, 0)

    def test_full_validation_runner_on_small_fixture(self):
        self.import_source()
        out = self.work / 'validation'
        result = subprocess.run([sys.executable, '-m', 'tests.full_validation',
                                 str(self.source), str(self.project), str(out)],
                                cwd=ROOT, capture_output=True, text=True, encoding='utf-8',
                                env={**os.environ, 'PYTHONUTF8': '1'})
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads((out / 'validation_report.json').read_text())
        self.assertEqual(report['status'], 'passed')
        self.assertEqual(report['build']['records'], 2)
        self.assertEqual((out / 'roundtrip.txt').read_bytes(), self.raw)

    def test_run_test_rejects_extra_file_argument(self):
        result = self.run_cli('--test', '--file', self.source)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('--test does not accept --file or --output', result.stderr)


if __name__ == '__main__':
    unittest.main()
