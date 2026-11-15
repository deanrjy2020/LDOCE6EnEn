import json, platform, subprocess, sys, venv
from pathlib import Path
root = Path(__file__).resolve().parents[1]
tools_dir = Path(__file__).resolve().parent
cfg = json.loads((tools_dir / 'toolchain.json').read_text())
min_py = tuple(int(x) for x in cfg.get('python_min', '3.10').split('.'))
assert sys.version_info >= min_py, f"Requires Python >={cfg.get('python_min', '3.10')}; got {platform.python_version()}"
allowed_systems = cfg.get('systems', [cfg.get('system')])
allowed_machines = [m.upper() for m in cfg.get('machines', [cfg.get('machine', '')])]
assert platform.system() in allowed_systems and platform.machine().upper() in allowed_machines, (
    f"Requires {', '.join(allowed_systems)} x64; got {platform.system()} {platform.machine()}"
)
target = root / '.venv'
if not target.exists():
    venv.EnvBuilder(with_pip=True).create(target)
python = target / ('Scripts/python.exe' if platform.system() == 'Windows' else 'bin/python')
subprocess.run([str(python), '-c', f"import sys; assert sys.version_info >= {min_py!r}"], check=True)
subprocess.run([str(python), '-m', 'pip', 'install', '--no-index', '--no-deps', '--require-hashes', '--find-links', str(root / 'vendor/wheels'), '-r', str(tools_dir / 'requirements.lock')], check=True)
subprocess.run([str(python), '-m', 'pip', 'check'], check=True)
print('Offline setup complete.')
