"""Tee a complete build command, including child processes, to a versioned log."""
from datetime import datetime
import os
from pathlib import Path
import subprocess
import sys

from build_version import read_version

LOGGED_BUILD = 'LDOCE_LOGGED_BUILD'


def run_logged(command, root, console=None):
    version = read_version(Path(root) / 'version.txt')
    path = Path(root) / 'build' / version.strftime('log_v%Y.%m.%d.txt')
    path.parent.mkdir(parents=True, exist_ok=True)
    console = sys.stdout.buffer if console is None else console
    env = {**os.environ, LOGGED_BUILD: '1', 'PYTHONUTF8': '1', 'PYTHONUNBUFFERED': '1'}
    with path.open('wb') as log:
        header = f'\n=== {datetime.now().isoformat(timespec="seconds")} {subprocess.list2cmdline(command)} ===\n'
        log.write(header.encode('utf-8'))
        log.flush()
        with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env) as process:
            while data := process.stdout.read1(65536):
                log.write(data)
                log.flush()
                console.write(data)
                console.flush()
            result = process.wait()
        log.write(f'\n=== Exit code: {result} ===\n'.encode('utf-8'))
    return result
