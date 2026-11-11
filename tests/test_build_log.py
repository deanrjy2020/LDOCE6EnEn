import io
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"tools"))
from build_log import run_logged


class BuildLogTests(unittest.TestCase):
    def test_complete_streams_exit_code_and_same_version_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); console=io.BytesIO()
            (root / 'version.txt').write_text('2001.02.03\n', encoding='utf-8')
            command=[sys.executable, '-c',
                     'import subprocess,sys; print("first run",flush=True); '
                     'subprocess.run([sys.executable,"-c","print(chr(0x4e2d))"]); '
                     'print("stderr failure",file=sys.stderr); sys.exit(7)']
            self.assertEqual(run_logged(command, root, console), 7)
            log=root/'build/log_v2001.02.03.txt'
            data=log.read_bytes()
            self.assertIn(b'first run', console.getvalue())
            self.assertIn('中'.encode('utf-8'), console.getvalue())
            self.assertIn(b'stderr failure', console.getvalue())
            self.assertIn(console.getvalue(), data)
            self.assertIn(b'Exit code: 7', data)
            second=io.BytesIO()
            self.assertEqual(run_logged([sys.executable, '-c', 'print("second run")'], root, second), 0)
            self.assertNotIn(b'first run', log.read_bytes())
            self.assertNotIn(b'stderr failure', log.read_bytes())
            self.assertIn(second.getvalue(), log.read_bytes())
            self.assertIn(b'Exit code: 0', log.read_bytes())
