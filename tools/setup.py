import json, platform, subprocess, sys, venv
from pathlib import Path
root = Path(__file__).resolve().parents[1]
tools_dir = Path(__file__).resolve().parent
cfg = json.loads((tools_dir / 'toolchain.json').read_text())
assert '.'.join(platform.python_version_tuple()[:2]) == cfg['python'], f"Requires Python {cfg['python']}.x; got {platform.python_version()}"
assert platform.system() == cfg['system'] and platform.machine().upper() == cfg['machine'], 'Requires Windows x64'
target = root / '.venv'
if not target.exists():
    venv.EnvBuilder(with_pip=True).create(target)
python = target / 'Scripts/python.exe'
subprocess.run([str(python), '-c', f"import platform; assert '.'.join(platform.python_version_tuple()[:2]) == {cfg['python']!r}"], check=True)
subprocess.run([str(python), '-m', 'pip', 'install', '--no-index', '--no-deps', '--require-hashes', '--find-links', str(root / 'vendor/wheels'), '-r', str(tools_dir / 'requirements.lock')], check=True)
subprocess.run([str(python), '-m', 'pip', 'check'], check=True)
print('Offline setup complete.')
