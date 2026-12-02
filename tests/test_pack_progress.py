import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class PackProgressTests(unittest.TestCase):
    def test_progress_is_condensed_only_in_github_actions(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, 'mdict_utils.py').write_text(
                'import sys\n'
                'print("Start packing")\n'
                'for count in (1, 9999, 10000, 10001, 10002):\n'
                '    print(f\'\\rScan "sample.txt": {count}\', end="")\n'
                'print()\n'
                'print("Pack to sample.mdx")\n'
                'print("Packing failed", file=sys.stderr)\n'
                'sys.exit(7)\n',
                encoding='utf-8',
            )
            for actions in ('false', 'true'):
                with self.subTest(actions=actions):
                    result = subprocess.run(
                        [sys.executable, '-c', "from tool import run; run('-a')"],
                        cwd=tmp,
                        env={**os.environ, 'PYTHONPATH': str(ROOT / 'tools'), 'GITHUB_ACTIONS': actions},
                        capture_output=True,
                        text=True,
                    )
                    counts = [1, 9999, 10000, 10001, 10002] if actions == 'false' else [10000, 10002]
                    self.assertEqual(result.stdout.split()[0:2], ['Start', 'packing'])
                    self.assertEqual(
                        [line for line in result.stdout.splitlines() if line.startswith('Scan ')],
                        [f'Scan "sample.txt": {count}' for count in counts],
                    )
                    self.assertTrue(result.stdout.endswith('Pack to sample.mdx\n'))
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn('Packing failed', result.stderr)
                    self.assertIn('exit status 7', result.stderr)
