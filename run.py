"""Single Python entry point; always run dictionary operations in the locked venv."""
import argparse
import json
import os
import re
from pathlib import Path
import subprocess
import sys
from time import perf_counter, sleep
from tools.build_version import read_version

ROOT = Path(__file__).resolve().parent
TTS_BATCH_SIZE = 10
TTS_BATCH_PAUSE_SECONDS = 60

def input_path(value):
    """Accept Git Bash drive paths even when MSYS argument conversion is disabled."""
    match = re.fullmatch(r'/([a-zA-Z])(?:/(.*))?', value)
    if os.name == 'nt' and match:
        value = f"{match[1]}:/{match[2] or ''}"
    return Path(value)

def section_range(value):
    """Parse an inclusive range of 1-based LLA source lines."""
    match = re.fullmatch(r'([0-9]+)(?:-([0-9]+))?', value)
    if not match:
        raise argparse.ArgumentTypeError('expected a positive line number (N) or range (START-END)')
    start = int(match[1])
    end = int(match[2]) if match[2] is not None else start
    if start < 1 or end < start:
        raise argparse.ArgumentTypeError('section numbers must be positive and in ascending order')
    return range(start, end + 1)


def get_default_reference():
    """Load versioned text header settings, without requiring the original MDX."""
    candidate = ROOT / 'config/mdx-header.xml'
    return candidate if candidate.is_file() else None


def get_default_build_output():
    version = read_version().strftime('v%Y.%m.%d')
    return ROOT / 'build' / f'LDOCE6EnEn_{version}' / 'LDOCE6EnEn.mdx'


def get_venv_python():
    candidate_win = ROOT / '.venv/Scripts/python.exe'
    candidate_posix = ROOT / '.venv/bin/python'
    if candidate_win.is_file():
        return candidate_win
    if candidate_posix.is_file():
        return candidate_posix
    return candidate_win if os.name == 'nt' else candidate_posix


def run_tests():
    python = get_venv_python()
    if not python.is_file():
        print('Environment missing. Run: python run.py --setup', file=sys.stderr)
        return 1
    env = {**os.environ, 'PYTHONUTF8': '1'}
    print('=== 1/3 Running Unit Tests ===', flush=True)
    unittest_cmd = [str(python), '-m', 'unittest', 'discover', '-s', 'tests', '-v']
    ret = subprocess.call(unittest_cmd, cwd=str(ROOT), env=env)
    print(f'Unit tests: exit {ret}', flush=True)
    if ret != 0:
        return ret
    print('\n=== 2/3 Running Smoke Test ===', flush=True)
    smoke_cmd = [str(python), str(ROOT / 'tests/smoke.py'), str(ROOT)]
    ret = subprocess.call(smoke_cmd, cwd=str(ROOT), env=env)
    print(f'Smoke test: exit {ret}', flush=True)
    if ret != 0:
        return ret
    print('\n=== 3/3 Running Reference MDX Test ===', flush=True)
    ref_cmd = [str(python), str(ROOT / 'tests/reference.py')]
    ret = subprocess.call(ref_cmd, cwd=str(ROOT), env=env)
    print(f'Reference test: exit {ret}', flush=True)
    if ret != 0:
        return ret
    try:
        (ROOT / 'build/tests').rmdir()
    except OSError:
        # Keep diagnostics or files belonging to another test run.
        pass
    print('\n=== All test suites passed ===', flush=True)
    return 0

def main():
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd in ('check', 'lookup'):
            sys.path.insert(0, str(ROOT / 'tools'))
            from dictionary_tools import main as maintenance_main
            return maintenance_main(sys.argv[1:])
        if cmd in ('extract-lla', 'extract'):
            sys.path.insert(0, str(ROOT / 'tools'))
            from extract_lla import main as extract_main
            return extract_main(sys.argv[2:])
    parser = argparse.ArgumentParser(
        description='LDOCE6 dictionary maintenance and packaging.',
        epilog='Maintenance: run.py check|lookup|extract-lla --help'
    )
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument('--build', action='store_true', help='Merge current dictionary shards, pack and verify MDX')
    actions.add_argument('--setup', action='store_true', help='Create/check the locked environment offline')
    actions.add_argument('--eudic-test', action='store_true', help='Test lookup and link navigation in the locally installed Eudic')
    actions.add_argument('--gen-tts', type=input_path, metavar='LLA_TXT', help='Generate and check LLA V1 MP3 and LRC per section')
    actions.add_argument('--pack', action='store_true', help=argparse.SUPPRESS)
    actions.add_argument('--unpack', action='store_true', help=argparse.SUPPRESS)
    actions.add_argument('--verify', action='store_true', help=argparse.SUPPRESS)
    parser.add_argument('--test', action='store_true', help='Run all test suites before building if --build is also given')
    parser.add_argument('--eudic-exe', type=input_path, help='Override the Eudic executable for --eudic-test')
    parser.add_argument('--section', type=section_range, metavar='N|START-END',
                        help='1-based line number or inclusive range for --gen-tts')

    parser.add_argument('--tts-provider', choices=('edge', 'azure'),
                        help='TTS backend (default: edge); Azure uses whole-section SSML with separate output')
    parser.add_argument('--section-break', type=int, metavar='SECONDS',
                        help='Seconds between TTS sections (default: 0; not added to batch pauses)')
    parser.add_argument('--batch-break', type=int, metavar='SECONDS',
                        help=f'Seconds between TTS batches (default: {TTS_BATCH_PAUSE_SECONDS}, 0 disables)')

    parser.add_argument('input', nargs='?', type=input_path, help=argparse.SUPPRESS)
    parser.add_argument('--file', type=input_path, help=argparse.SUPPRESS)
    parser.add_argument('--output', type=input_path, help=argparse.SUPPRESS)
    parser.add_argument('--reference', nargs='?', const='__BASELINE__', type=input_path, help=argparse.SUPPRESS)
    parser.add_argument('--no-reference', action='store_true', help=argparse.SUPPRESS)
    parser.add_argument('--update-md5', action='store_true', help='Accept new MD5 checksums after a successful --build')
    args = parser.parse_args()
    if args.update_md5 and not args.build:
        parser.error('--update-md5 requires --build')
    if args.eudic_exe is not None and not args.eudic_test:
        parser.error('--eudic-exe requires --eudic-test')
    if args.tts_provider is not None and args.gen_tts is None:
        parser.error('--tts-provider requires --gen-tts')
    if args.section is not None and args.gen_tts is None:
        parser.error('--section requires --gen-tts')
    for option, seconds in (('--section-break', args.section_break), ('--batch-break', args.batch_break)):
        if seconds is not None:
            if args.gen_tts is None:
                parser.error(f'{option} requires --gen-tts')
            if seconds < 0:
                parser.error(f'{option} must be a nonnegative number of seconds')
    other_action = args.setup or args.pack or args.unpack or args.verify or args.eudic_test or args.gen_tts is not None
    if args.test and other_action:
        parser.error('--test can only be combined with --build')
    if not (args.test or args.build or other_action):
        parser.error('Specify an action: --test, --build, --setup, --eudic-test, or --gen-tts')
    if args.reference is not None and args.no_reference:
        parser.error('--reference and --no-reference cannot be combined')
    is_build = args.build or args.pack

    if args.gen_tts is not None:
        if args.section is None:
            parser.error('--gen-tts requires --section N or START-END')
        if (args.file is not None or args.output is not None or args.input is not None
                or args.reference is not None or args.no_reference):
            parser.error('--gen-tts does not accept dictionary build options')
        sys.path.insert(0, str(ROOT / 'tools'))
        sys.path.insert(0, str(ROOT / 'tools/lla_tts'))
        from generate_lla_tts import generate_v1_section

        provider_options = {'provider': args.tts_provider} if args.tts_provider == 'azure' else {}
        section_break = args.section_break or 0
        batch_break = TTS_BATCH_PAUSE_SECONDS if args.batch_break is None else args.batch_break
        range_label = f'{args.section.start:04d}-{args.section.stop - 1:04d}' if len(args.section) > 1 else None
        first_audio_wait = {'seconds': 0.0, 'segments': 0}
        exit_code = 0
        for index, section in enumerate(args.section, start=1):
            try:
                generate_v1_section(args.gen_tts, section, ROOT / 'build/LLA', range_label=range_label,
                                    first_audio_wait=first_audio_wait, **provider_options)
            except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
                print(f'--gen-tts: section {section} failed: {error}', file=sys.stderr)
                exit_code = 1
                break
            if index < len(args.section):
                at_batch_boundary = index % TTS_BATCH_SIZE == 0
                pause = max(section_break, batch_break) if at_batch_boundary else section_break
                if pause:
                    next_unit = 'batch' if at_batch_boundary and batch_break else 'section'
                    print(f'Finished {index}/{len(args.section)} sections; '
                          f'waiting {pause} seconds before the next {next_unit}.', flush=True)
                    sleep(pause)
        total = first_audio_wait['seconds']
        segments = first_audio_wait['segments']
        average = f'{total / segments:.2f}s' if segments else 'n/a'
        print(f'TTS first-audio wait (including retries): {total:.2f}s total, '
              f'{average} per segment across {segments} attempted segment(s).', flush=True)
        return exit_code

    if args.eudic_test:
        if (args.file is not None or args.output is not None or args.input is not None
                or args.reference is not None or args.no_reference):
            parser.error('--eudic-test does not accept dictionary build options')
        from tests.eudic.eudic_test import run_eudic_test
        return run_eudic_test(ROOT, args.eudic_exe)

    env = {**os.environ, 'PYTHONUTF8': '1'}
    if args.setup:
        if args.file is not None or args.output is not None or args.input is not None:
            parser.error('--setup does not accept --file or --output')
        return subprocess.call([sys.executable, str(ROOT / 'tools/setup.py')], env=env)
    if args.test and not args.build:
        if args.file is not None or args.output is not None or args.input is not None:
            parser.error('--test does not accept --file or --output')
        return run_tests()

    if args.build:
        try:
            read_version()
        except ValueError as error:
            parser.error(str(error))
        if args.file is not None or args.input is not None:
            parser.error('--build always reads dictionary/; it does not accept a TXT input')
        reference = None
        if not args.no_reference:
            if args.reference is None or args.reference == Path('__BASELINE__'):
                reference = get_default_reference()
            else:
                reference = args.reference.resolve()
            if reference is None or not reference.is_file():
                parser.error('Header config missing: config/mdx-header.xml. Restore it or explicitly use --no-reference.')
        if not (ROOT / 'dictionary/resources').is_dir():
            parser.error('Resource directory missing: dictionary/resources')
        if not (ROOT / 'release_notes.txt').is_file():
            parser.error('Release notes missing: release_notes.txt')
        if not (ROOT / 'features.txt').is_file():
            parser.error('Features file missing: features.txt')
        target = (args.output or get_default_build_output()).resolve()
        if target.exists():
            parser.error(f'Refusing to overwrite: {target}. Specify a new --output.')
        if target.with_suffix('.txt').exists():
            parser.error(f'Refusing to overwrite: {target.with_suffix(".txt")}. Specify a new --output.')
        if target.suffix != '.mdx' or target.is_relative_to((ROOT / 'dictionary').resolve()):
            parser.error('Output must be a .mdx outside dictionary/')
        python = get_venv_python()
        if not python.is_file():
            print('Environment missing. Run: python run.py --setup', file=sys.stderr)
            return 1
        if args.test:
            result = run_tests()
            if result:
                return result
        command = [str(python), str(ROOT / 'tools/build_dictionary.py'),
                   '--project', str(ROOT / 'dictionary'), '--output', str(target),
                   '--resources', str(ROOT / 'dictionary/resources'),
                   '--release-notes', str(ROOT / 'release_notes.txt'),
                   '--features', str(ROOT / 'features.txt')]
        if reference is not None:
            command.extend(['--reference', str(reference)])
        if args.update_md5:
            command.append('--update-md5')
        ret = subprocess.call(command, env=env)
        status = 'OK' if ret == 0 else f'FAILED (exit {ret})'
        print(f'\n=== Build {status} ===', flush=True)
        return ret

    source_input = args.file or args.input
    if source_input is None:
        parser.error('--file is required')
    source = source_input.resolve()
    if not source.exists():
        parser.error(f'Input does not exist: {source}')
    if args.unpack and (not source.is_file() or source.suffix not in ('.mdx', '.mdd')):
        parser.error('--unpack requires a .mdx or .mdd file (not .md)')
    if is_build and source.is_file() and source.suffix.lower() != '.txt':
        parser.error('--build requires a .txt file or resource directory')

    out_dir = ROOT / 'build'
    out_dir.mkdir(exist_ok=True)
    target = args.output
    if target is None:
        if args.unpack:
            target = out_dir / (source.name + '.unpacked')
        elif source.is_dir():
            target = out_dir / (source.name + '.mdd')
        else:
            target = out_dir / source.with_suffix('.mdx').name

    if args.verify and not target.exists():
        parser.error(f'Archive to verify does not exist: {target}')

    ref_arg = None
    if args.reference is not None:
        if not is_build:
            parser.error('--reference is only valid with --build')
        if args.reference == Path('__BASELINE__'):
            ref_arg = get_default_reference()
            if ref_arg is None:
                parser.error('Header config missing: config/mdx-header.xml')
        else:
            ref_arg = args.reference.resolve()
            if not ref_arg.is_file():
                parser.error(f'Reference file does not exist: {ref_arg}')
    elif args.build and not args.no_reference and source.is_file() and source.suffix.lower() == '.txt':
        ref_arg = get_default_reference()

    python = get_venv_python()
    if not python.is_file():
        parser.error('Environment missing. Run: python run.py --setup')
    action = 'pack' if is_build else 'unpack' if args.verify is False and args.unpack else 'verify'
    command = [str(python), str(ROOT / 'tools/tool.py'), action, str(source), str(target.resolve())]
    if ref_arg is not None:
        command.extend(['--reference', str(ref_arg)])
    return subprocess.call(command, env=env)

if __name__ == '__main__':
    started = perf_counter()
    report_total = True
    try:
        if '--build' in sys.argv[1:]:
            sys.path.insert(0, str(ROOT / 'tools'))
            from build_log import LOGGED_BUILD, run_logged
            if os.environ.get(LOGGED_BUILD) != '1':
                sys.exit(run_logged([sys.executable, '-u', str(Path(__file__).resolve()), *sys.argv[1:]], ROOT))
            report_total = False  # The outer invocation times the logged build.
        sys.exit(main())
    finally:
        if report_total:
            sys.stdout.flush()
            print(f'=== Total time: {perf_counter() - started:.3f} s ===', file=sys.stderr, flush=True)
