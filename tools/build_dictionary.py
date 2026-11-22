"""Build only from current editable shards. The merged TXT is kept next to the MDX."""
from pathlib import Path
import hashlib
import shutil
import subprocess
import sys
from time import perf_counter

from dictionary_tools import merge_dictionary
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

def build_dictionary(project, target, reference, pack_runner=None, resources=None,
                     md5_file=None, update_md5=False, release_notes_file=None):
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
    target.parent.mkdir(parents=True, exist_ok=True)
    print(f'Merging current shards to {merged} ...', flush=True)
    t0 = perf_counter()
    merge_dictionary(project, merged)
    print(f'Merge: {perf_counter() - t0:.1f} s', flush=True)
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
        verify_md5(checksums, md5_file, update=update_md5)
        shutil.copyfile(md5_file, target.parent / md5_file.name)
        print(f'Copied: {target.parent / md5_file.name}', flush=True)
        if release_notes_file is not None:
            shutil.copyfile(release_notes_file, target.parent / release_notes_file.name)
            print(f'Copied: {target.parent / release_notes_file.name}', flush=True)

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--project', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--reference', type=Path)
    parser.add_argument('--resources', type=Path, help='directory whose files are copied next to the MDX')
    parser.add_argument('--md5-file', type=Path, default=ROOT / 'md5.txt')
    parser.add_argument('--release-notes', type=Path, default=ROOT / 'release_notes.txt')
    parser.add_argument('--update-md5', action='store_true')
    args = parser.parse_args()
    try:
        build_dictionary(args.project, args.output, args.reference, resources=args.resources,
                         md5_file=args.md5_file, update_md5=args.update_md5,
                         release_notes_file=args.release_notes)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f'ERROR: {exc}')
