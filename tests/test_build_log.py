from datetime import date
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"tools"))
from build_log import run_logged


class BuildLogTests(unittest.TestCase):
    def test_complete_streams_exit_code_and_same_day_overwrite(self):
        with tempfile.TemporaryDirectory() as temp, patch('build_log.date') as clock:
            clock.today.return_value = date(2026, 1, 2)
            root=Path(temp); console=io.BytesIO()
            command=[sys.executable, '-c',
                     'import subprocess,sys; print("first run",flush=True); '
                     'subprocess.run([sys.executable,"-c","print(chr(0x4e2d))"]); '
                     'print("stderr failure",file=sys.stderr); sys.exit(7)']
            self.assertEqual(run_logged(command, root, console), 7)
            log=root/'build/log_v.2026.01.02.txt'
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
