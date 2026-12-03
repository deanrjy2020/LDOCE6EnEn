"""Git Bash wrappers call this Windows Python entry point."""
import argparse
from collections import Counter
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile

from fsutil import move_with_retry, md5_digest
from build_version import read_version

ROOT = Path(__file__).resolve().parents[1]

def check_environment():
    cfg = json.loads((ROOT / 'tools/toolchain.json').read_text())
    min_py = tuple(int(x) for x in cfg.get('python_min', '3.10').split('.'))
    if sys.version_info < min_py:
        raise ValueError(f"Requires Python >={cfg.get('python_min', '3.10')}; got {platform.python_version()}")
    allowed_systems = cfg.get('systems', [cfg.get('system')])
    allowed_machines = [m.upper() for m in cfg.get('machines', [cfg.get('machine', '')])]
    if platform.system() not in allowed_systems or platform.machine().upper() not in allowed_machines:
        raise ValueError(f'Unsupported platform: {platform.system()} {platform.machine()}')
    for name, version in cfg['packages'].items():
        if importlib.metadata.version(name) != version:
            raise ValueError(f'{name} version changed; run run.py --setup')

def run(*args):
    command = [sys.executable, '-m', 'mdict_utils', *map(str, args)]
    env = {**os.environ, 'PYTHONUTF8': '1'}
    if env.get('GITHUB_ACTIONS') != 'true' or '-a' not in args:
        subprocess.run(command, check=True, env=env)
        return

    # The packer updates one terminal line with CR, which Actions logs as separate lines.
    scan_progress = re.compile(r'Scan ".*": ([0-9]+)\n')
    with subprocess.Popen(command, env=env, stdout=subprocess.PIPE, encoding='utf-8') as process:
        pending_scan = None
        for line in process.stdout:
            match = scan_progress.fullmatch(line)
            if match:
                pending_scan = line
                if int(match[1]) % 10_000 == 0:
                    print(line, end='', flush=True)
                    pending_scan = None
                continue
            if pending_scan is not None:
                print(pending_scan, end='', flush=True)
                pending_scan = None
            print(line, end='', flush=True)
        if pending_scan is not None:
            print(pending_scan, end='', flush=True)
        if returncode := process.wait():
            raise subprocess.CalledProcessError(returncode, command)

_IO_BUF = 2 * 1024 * 1024  # 2 MiB read/write buffer for large TXT files

def entries(path):
    """Compare unordered entries, preserving duplicate multiplicity and body whitespace.
    Only CRLF/LF differences are normalized. An end marker must occupy its own line.
    """
    result = Counter()
    key = None
    body_parts = []
    with Path(path).open('rb', buffering=_IO_BUF) as stream:
        for line in stream:
            stripped = line.rstrip(b'\r\n')
            if stripped == b'</>':
                if key is None or not body_parts:
                    raise ValueError(f'Malformed entry in {path}')
                # Reconstruct body with LF line endings (same as text newline=None).
                value = b'\n'.join(body_parts) + b'\n'
                result[(key, hashlib.sha256(value).hexdigest())] += 1
                key = None
                body_parts = []
            elif key is None:
                key = stripped.lstrip(b'\xef\xbb\xbf').decode('utf-8')
                if not key or key != key.strip():
                    raise ValueError('Empty or padded headword is unsupported')
            else:
                body_parts.append(stripped)
    if key is not None:
        raise ValueError('Missing final </> marker')
    if not result:
        raise ValueError('Empty dictionary')
    return result

def files(path):
    return {str(p.relative_to(path)).replace('\\', '/'): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in Path(path).rglob('*') if p.is_file()}

def compare(source, archive):
    with tempfile.TemporaryDirectory(prefix='ldoce-verify-') as tmp:
        run('-x', archive, '-d', tmp)
        if archive.suffix == '.mdx':
            expected = entries(source)
            actual = entries(Path(tmp) / (archive.name + '.txt'))
            kind = 'entries (including duplicates)'
            count = sum(expected.values())
        else:
            expected, actual = files(source), files(Path(tmp))
            kind, count = 'resource files', len(expected)
        if expected != actual:
            raise ValueError(f'Round-trip mismatch: {source} vs {archive}')
        return {'verified': True, 'count': count, 'kind': kind,
                'archive_sha256': hashlib.sha256(archive.read_bytes()).hexdigest()}

def main():
    p = argparse.ArgumentParser()
    p.add_argument('action', choices=['pack', 'unpack', 'verify'])
    p.add_argument('source', type=Path)
    p.add_argument('target', type=Path)
    p.add_argument('--reference', type=Path)
    args = p.parse_args()
    check_environment()
    source, target = args.source.resolve(), args.target.resolve()
    if not source.exists():
        raise ValueError(f'Missing input: {source}')
    if args.action == 'verify':
        if target.suffix not in ('.mdx', '.mdd') or not target.is_file():
            raise ValueError('Second argument must be an existing .mdx or .mdd')
        print(json.dumps(compare(source, target), indent=2))
        return
    if target.exists():
        raise ValueError(f'Refusing to overwrite: {target}')
    if args.action == 'unpack':
        if source.suffix not in ('.mdx', '.mdd'):
            raise ValueError('Input extension must be lowercase .mdx or .mdd')
        run('-x', source, '-d', target)
        return
    if target.suffix not in ('.mdx', '.mdd'):
        raise ValueError('Output extension must be lowercase .mdx or .mdd')
    if target.suffix == '.mdx':
        if not source.is_file():
            raise ValueError('MDX source must be a UTF-8 text file')
        entries(source)
    elif not source.is_dir():
        raise ValueError('MDD source must be a resource directory')
    if source.is_dir() and target.is_relative_to(source):
        raise ValueError('Output must be outside resource directory')
    if args.reference is not None:
        if args.action != 'pack' or target.suffix != '.mdx':
            raise ValueError('--reference requires MDX packing')
        from reference_mdx import validate_reference, apply_reference
        validate_reference(args.reference)
    cfg = json.loads((ROOT / 'config/build.json').read_text())
    if args.reference is not None and cfg['encoding'].lower().replace('-', '') != 'utf8':
        raise ValueError('Reference mode requires UTF-8 build config')
    target.parent.mkdir(parents=True, exist_ok=True)
    version = read_version() if target.suffix == '.mdx' else None
    # Only publish after successful round-trip; temp output stays on same filesystem.
    with tempfile.TemporaryDirectory(prefix='.ldoce-build-', dir=target.parent) as tmp:
        staged = Path(tmp) / target.name
        run('--title', ROOT / 'config/title.html', '--description', ROOT / 'config/description.html',
            '--encoding', cfg['encoding'], '--key-size', cfg['key_size_kib'],
            '--record-size', cfg['record_size_kib'], '-a', source, staged)
        reference_report = apply_reference(staged, args.reference, version) if args.reference is not None else None
        if target.suffix == '.mdx' and args.reference is None:
            from reference_mdx import apply_creation_date
            apply_creation_date(staged, version)
        report = compare(source, staged)
        if reference_report is not None:
            report['reference_metadata'] = reference_report
            if args.reference.suffix.lower() == '.mdx':
                with args.reference.open('rb') as stream:
                    original_md5 = md5_digest(stream)
                with staged.open('rb') as stream:
                    packed_md5 = md5_digest(stream)
                report.update(original_md5=original_md5, packed_md5=packed_md5, binary_identical=original_md5 == packed_md5)
        if target.exists():
            raise ValueError(f'Refusing to overwrite: {target}')
        move_with_retry(staged, target, replace=True)
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    try:
        main()
    except (ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f'ERROR: {exc}')
