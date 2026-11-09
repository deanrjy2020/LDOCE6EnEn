"""Build only from current editable shards. The merged TXT is kept next to the MDX."""
from pathlib import Path
import shutil
import subprocess
import sys

from dictionary_tools import merge_dictionary
from reference_mdx import validate_reference

ROOT = Path(__file__).resolve().parents[1]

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

def build_dictionary(project, target, reference, pack_runner=None, resources=None):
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
    merge_dictionary(project, merged)
    if pack_runner is not None:
        pack_runner(merged, target, reference)
    else:
        command = [sys.executable, str(ROOT / 'tools/tool.py'), 'pack', str(merged), str(target)]
        if reference is not None:
            command.extend(['--reference', str(reference)])
        subprocess.run(command, check=True)
    for source, destination in plan:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        print(f'Copied resource: {destination}', flush=True)

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--project', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--reference', type=Path)
    parser.add_argument('--resources', type=Path, help='directory whose files are copied next to the MDX')
    args = parser.parse_args()
    try:
        build_dictionary(args.project, args.output, args.reference, resources=args.resources)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f'ERROR: {exc}')
