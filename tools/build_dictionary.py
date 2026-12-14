"""Build only from current editable shards. The merged TXT is kept next to the MDX."""
from collections import defaultdict
from pathlib import Path
import hashlib
import re
import shutil
import subprocess
import sys
from time import perf_counter

from dictionary_tools import _load_manifest, merge_dictionary
from lookup_keys import auxiliary_records, lookup_key
from reference_mdx import validate_reference
from build_checksums import verify_md5
from fsutil import md5_digest

ROOT = Path(__file__).resolve().parents[1]

def print_md5s(directory):
    """Print binary md5sum lines for all output files, including nested resources."""
    checksums = {}
    for path in sorted(Path(directory).rglob('*')):
        if not path.is_file():
            continue
        with path.open('rb') as stream:
            digest = md5_digest(stream)
        absolute = path.resolve()
        if absolute.is_relative_to(ROOT):
            display = absolute.relative_to(ROOT).as_posix()
        elif absolute.drive.endswith(':'):
            display = '/' + absolute.drive[0].lower() + absolute.as_posix()[2:]
        else:
            display = absolute.as_posix()
        print(f'{digest} *{display}', flush=True)
        checksums[path.relative_to(directory).as_posix()] = digest
    return checksums


def _run_git(args, repo_root=ROOT):
    """Run a git command in repo_root and return stripped stdout, or None on error."""
    try:
        result = subprocess.run(
            ['git', *args],
            cwd=repo_root,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace',
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip('\r\n')


def _format_build_git_info(repo_root=ROOT):
    """Format top commit and git diff --stat summary for the output md5.txt."""
    commit = _run_git(['log', '-1', '--oneline'], repo_root=repo_root)
    if not commit:
        return ''
    diff_stat = _run_git(['diff', 'HEAD', '--stat'], repo_root=repo_root)
    lines = [
        '',
        '# Build info',
        '# Built from commit:',
        commit,
        '',
        '# Working tree diff (git diff --stat):',
    ]
    if diff_stat:
        lines.extend(diff_stat.splitlines())
    else:
        lines.append('Clean (no uncommitted changes).')
    return '\n'.join(lines) + '\n'


def _append_build_git_info(output_snapshot, repo_root=ROOT):
    """Append human-readable git commit and diff summary to output md5.txt."""
    info = _format_build_git_info(repo_root=repo_root)
    if not info:
        return
    with Path(output_snapshot).open('a', encoding='utf-8', newline='\n') as stream:
        stream.write(info)

def plan_resources(resources, target):
    """Return (source, destination) pairs: every file keeps its relative path next to the MDX."""
    resources = Path(resources)
    if not resources.is_dir():
        raise ValueError(f'Missing resource directory: {resources}')
    plan = []
    for source in sorted(path for path in resources.rglob('*') if path.is_file()):
        destination = target.parent / source.relative_to(resources)
        if destination in (target, target.with_suffix('.txt')):
            raise ValueError(f'Refusing to overwrite: {destination}')
        if destination.exists():
            # An identical file from an earlier build is fine; a different one is not.
            if not destination.is_file() or destination.read_bytes() != source.read_bytes():
                raise ValueError(f'Refusing to overwrite: {destination}')
            continue
        plan.append((source, destination))
    return plan

_REFLINE_LINK_RE = re.compile(r'href="entry://([^"#]+)(?:#([0-9a-f]+)_([^"]+))?"')


def _refline_entry_and_key(line):
    match = _REFLINE_LINK_RE.search(line)
    if not match:
        return None, ()
    entry_name, _, anchor = match.groups()
    if not anchor:
        return entry_name.casefold(), ()
    parts = re.split(r'(\d+)', anchor)
    key = tuple((0, int(p)) if p.isdigit() else (1, p.casefold()) for p in parts)
    return entry_name.casefold(), key


def sort_same_entry_reflines(reflines):
    """Sort reflines pointing to the same target entry in ascending anchor order."""
    if len(reflines) < 2:
        return list(reflines)
    positions_by_entry = defaultdict(list)
    items_by_entry = defaultdict(list)
    for idx, line in enumerate(reflines):
        entry, key = _refline_entry_and_key(line)
        if entry is None:
            continue
        positions_by_entry[entry].append(idx)
        items_by_entry[entry].append((key, idx, line))
    result = list(reflines)
    for entry, positions in positions_by_entry.items():
        if len(positions) < 2:
            continue
        sorted_items = sorted(items_by_entry[entry], key=lambda item: (item[0], item[1]))
        for pos, (_, _, line) in zip(positions, sorted_items):
            result[pos] = line
    return result


def _merge_jump_files(extra_dir):
    """Merge entries-jumps/*.txt, combining reflines when multiple files share a key (case-insensitive)."""
    records_by_cf = defaultdict(list)
    display_key_by_cf = {}
    # Process phrasal_verbs.txt before lexical_units.txt for consistent line ordering
    jump_files = sorted(extra_dir.glob('*.txt'), key=lambda p: (p.name != 'phrasal_verbs.txt', p.name))
    for extra_file in jump_files:
        for key, body in auxiliary_records(extra_file):
            if body.startswith('@@@LINK='):
                raise ValueError(f'Redirect in jump-card file: {extra_file}: {key!r}')
            key_cf = key.casefold()
            display_key_by_cf.setdefault(key_cf, key)
            records_by_cf[key_cf].append(body)
        print(f'Loaded entries-jumps entries: {extra_file.name}', flush=True)

    if not records_by_cf:
        return b''

    out_records = []
    merged_count = 0
    for key_cf, bodies in records_by_cf.items():
        key = display_key_by_cf[key_cf]
        if len(bodies) == 1:
            out_records.append(f'{key}\n{bodies[0]}\n</>')
            continue
        merged_count += 1
        reflines = []
        for body in bodies:
            for line in body.splitlines():
                if '<div class="refline">' in line and line not in reflines:
                    reflines.append(line)
        reflines = sort_same_entry_reflines(reflines)
        merged_body = '\n'.join([
            '<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css"><div class="entry"><div class="phrvbref">',
            *reflines,
            '</div></div>',
        ])
        out_records.append(f'{key}\n{merged_body}\n</>')

    if merged_count:
        print(f'Merged {merged_count} shared jump keys across entries-jumps', flush=True)
    return ('\n'.join(out_records) + '\n').encode('utf-8')


def _append_extra_bytes(merged, extra_bytes):
    if not extra_bytes:
        return
    with merged.open('r+b') as stream:
        stream.seek(0, 2)
        if stream.tell() > 0:
            stream.seek(stream.tell() - 1)
            if stream.read(1) != b'\n':
                stream.seek(0, 2)
                stream.write(b'\n')
        stream.seek(0, 2)
        stream.write(extra_bytes)
        if not extra_bytes.endswith(b'\n'):
            stream.write(b'\n')


def validate_redirects(project, jump_keys, link_files):
    manifest = _load_manifest(project)
    normal = {r['key'].casefold() for chunk in manifest['chunks'] for r in chunk['records']}
    normal.update(key.casefold() for key in jump_keys)
    occupied = {lookup_key(key) for key in normal}
    for path in link_files:
        for alias, body in auxiliary_records(path):
            target = body.removeprefix('@@@LINK=')
            if not body.startswith('@@@LINK=') or target.casefold() not in normal:
                raise ValueError(f'Invalid redirect target: {path}: {alias!r} -> {target!r}')
            folded = lookup_key(alias)
            if not folded or folded in occupied:
                raise ValueError(f'Conflicting redirect key: {path}: {alias!r}')
            occupied.add(folded)


def build_dictionary(project, target, reference, pack_runner=None, resources=None,
                     md5_file=None, update_md5=False, release_notes_file=None,
                     features_file=None):
    project, target = Path(project), Path(target)
    if target.exists():
        raise ValueError(f'Refusing to overwrite: {target}')
    if target.suffix != '.mdx':
        raise ValueError('Build output must end with .mdx')
    if target.resolve().is_relative_to(project.resolve()):
        raise ValueError('Build output must be outside dictionary/')
    if reference is not None:
        validate_reference(reference)
    merged = target.with_suffix('.txt')
    if merged.exists():
        raise ValueError(f'Refusing to overwrite: {merged}')
    plan = plan_resources(resources, target) if resources is not None else []
    destinations = {target, merged, *(destination for _, destination in plan)}
    for source in (release_notes_file, features_file):
        if source is None:
            continue
        source = Path(source)
        destination = target.parent / source.name
        if not source.is_file() or destination in destinations or destination.exists():
            raise ValueError(f'Cannot copy build document: {source} -> {destination}')
        plan.append((source, destination))
        destinations.add(destination)
    jump_dir = project / 'entries-jumps'
    links_dir = project / 'entries-links'
    link_files = sorted(links_dir.glob('*.txt'))
    if link_files:
        jump_keys = (key for path in jump_dir.glob('*.txt') for key, _ in auxiliary_records(path))
        validate_redirects(project, jump_keys, link_files)
    target.parent.mkdir(parents=True, exist_ok=True)
    print(f'Merging current shards to {merged} ...', flush=True)
    t0 = perf_counter()
    merge_dictionary(project, merged)
    print(f'Merge: {perf_counter() - t0:.1f} s', flush=True)
    if jump_dir.is_dir():
        _append_extra_bytes(merged, _merge_jump_files(jump_dir))
    for extra_file in link_files:
        extra_bytes = extra_file.read_bytes()
        if extra_bytes:
            _append_extra_bytes(merged, extra_bytes)
            print(f'Appended entries-links entries: {extra_file.name}', flush=True)
    t1 = perf_counter()
    if pack_runner is not None:
        pack_runner(merged, target, reference)
    else:
        command = [sys.executable, str(ROOT / 'tools/tool.py'), 'pack', str(merged), str(target)]
        if reference is not None:
            command.extend(['--reference', str(reference)])
        subprocess.run(command, check=True)
    print(f'Pack + verify: {perf_counter() - t1:.1f} s', flush=True)
    for source, destination in plan:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        print(f'Copied resource: {destination}', flush=True)
    checksums = print_md5s(target.parent)
    if md5_file is not None:
        checksums = {name: digest for name, digest in checksums.items()
                     if Path(name).name.startswith(target.stem)}
        output_snapshot = target.parent / md5_file.name
        if update_md5 and output_snapshot.resolve() != Path(md5_file).resolve():
            verify_md5(checksums, output_snapshot, update=True)
        verify_md5(checksums, md5_file, update=update_md5)
        if not update_md5:
            shutil.copyfile(md5_file, output_snapshot)
        if output_snapshot.resolve() != Path(md5_file).resolve():
            _append_build_git_info(output_snapshot)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--project', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--reference', type=Path)
    parser.add_argument('--resources', type=Path, help='directory whose files are copied next to the MDX')
    parser.add_argument('--md5-file', type=Path, default=ROOT / 'md5.txt')
    parser.add_argument('--release-notes', type=Path, default=ROOT / 'release_notes.txt')
    parser.add_argument('--features', type=Path, default=ROOT / 'features.txt')
    parser.add_argument('--update-md5', action='store_true')
    args = parser.parse_args()
    try:
        build_dictionary(args.project, args.output, args.reference, resources=args.resources,
                         md5_file=args.md5_file, update_md5=args.update_md5,
                         release_notes_file=args.release_notes,
                         features_file=args.features)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f'ERROR: {exc}')
