from contextlib import redirect_stderr, redirect_stdout
from datetime import timedelta
from types import SimpleNamespace
from io import StringIO
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch


def load_generator(script):
    with patch.object(sys, 'path', [str(script.parent), *sys.path]):
        return runpy.run_path(str(script))


class GenerateLlaTtsTests(unittest.TestCase):
    def test_failed_release_restores_old_files_and_removes_new_files(self):
        script = Path(__file__).resolve().parents[1] / 'tools/lla_tts/generate_lla_tts.py'
        lrc = Mock()
        lrc.srt_to_lrc.side_effect = lambda _, path: path.write_bytes(b'new LRC')
        check = Mock()

        def audit(mp3, **kwargs):
            report = mp3.with_suffix('.pauses.json')
            report.write_bytes(b'new report')
            return report

        check.audit_v1.side_effect = audit
        edge = Mock()
        edge.SubMaker.return_value.get_srt.return_value = 'new SRT'
        with patch.dict(sys.modules, {'srt_to_lrc': lrc}):
            synthesize = load_generator(script)['synthesize_section']

        def encode(*args, pcm):
            args[-1].write_bytes(b'new MP3')

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / 'checks'
            delivery = Path(temporary) / 'delivery'
            output.mkdir()
            delivery.mkdir()
            mp3 = delivery / 'section-0001-uncut.mp3'
            lyrics = mp3.with_suffix('.lrc')
            report = output / 'section-0001-uncut.pauses.json'
            for path, contents in ((mp3, b'old MP3'), (lyrics, b'old LRC'), (report, b'old report')):
                path.write_bytes(contents)
            replace = Path.replace

            def fail_mp3(path, target):
                if target == mp3:
                    raise PermissionError('MP3 is open in a player')
                return replace(path, target)

            with patch.dict(synthesize.__globals__, {
                'plan_section': Mock(return_value=('First', [('First', 2000)])),
                'load_pauses': Mock(return_value={2000: b'\0\0'}),
                'text_to_mp3': Mock(return_value=Mock(cues=[])),
                'decode_pcm': Mock(return_value=b'\0\0'),
                'ffmpeg': encode,
            }), patch.dict(sys.modules, {'aiohttp': Mock(), 'check_lla_tts': check, 'edge_tts': edge}), \
                    patch.object(Path, 'replace', fail_mp3), patch('time.sleep'):
                with self.assertRaisesRegex(PermissionError, 'MP3 is open'):
                    synthesize(None, 1, output, output, keep_edge_silence=True, delivery_dir=delivery)
            self.assertEqual(mp3.read_bytes(), b'old MP3')
            self.assertEqual(lyrics.read_bytes(), b'old LRC')
            self.assertEqual(report.read_bytes(), b'old report')
            self.assertEqual(list(output.iterdir()), [report])

    def test_source_mp3_decode_is_strict(self):
        script = Path(__file__).resolve().parents[1] / 'tools/lla_tts/generate_lla_tts.py'
        with patch.dict(sys.modules, {'srt_to_lrc': Mock()}):
            decode = load_generator(script)['decode_pcm']
        ffmpeg = Mock(return_value=b'\0\0')
        with patch.dict(decode.__globals__, {'ffmpeg': ffmpeg}):
            self.assertEqual(decode(Path('speech.mp3')), b'\0\0')
        args = ffmpeg.call_args.args
        self.assertIn('-xerror', args)
        self.assertEqual(args[args.index('-err_detect') + 1], 'explode')

    def test_retries_only_the_interrupted_or_undecodable_segment(self):
        class NoAudioReceived(Exception):
            pass

        class IncompleteAudio(Exception):
            pass

        script = Path(__file__).resolve().parents[1] / 'tools/lla_tts/generate_lla_tts.py'
        edge = Mock()
        edge.exceptions.NoAudioReceived = NoAudioReceived
        edge.exceptions.IncompleteAudio = IncompleteAudio
        edge.SubMaker.return_value.get_srt.return_value = 'subtitles'
        lrc = Mock()
        lrc.srt_to_lrc.side_effect = lambda _, path: path.touch()
        check = Mock()

        def audit(mp3, **kwargs):
            report = mp3.with_suffix('.pauses.json')
            report.touch()
            return report

        check.audit_v1.side_effect = audit
        with patch.dict(sys.modules, {'srt_to_lrc': lrc}):
            synthesize = load_generator(script)['synthesize_section']
        cue_result = Mock(cues=[])
        speech = Mock(side_effect=[cue_result, IncompleteAudio('connection interrupted'), cue_result, cue_result])
        decode = Mock(side_effect=[b'\0\0', subprocess.CalledProcessError(1, 'ffmpeg'), b'\0\0'])

        def encode(*args, pcm):
            args[-1].write_bytes(pcm)

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            with patch.dict(synthesize.__globals__, {
                'plan_section': Mock(return_value=('First', [('First', 500), ('Second', 2000)])),
                'load_pauses': Mock(return_value={500: b'\0\0', 2000: b'\0\0'}),
                'text_to_mp3': speech, 'decode_pcm': decode, 'ffmpeg': encode,
            }), patch.dict(sys.modules, {'aiohttp': Mock(ClientError=ConnectionError),
                                         'check_lla_tts': check, 'edge_tts': edge}), patch('time.sleep'):
                result = synthesize(None, 1, output, output, keep_edge_silence=True)
            self.assertEqual(result.read_bytes(), b'\0' * 8)
        self.assertEqual([call.args[0] for call in speech.call_args_list], ['First', 'Second', 'Second', 'Second'])

    def test_run_gen_tts_resumes_segments_across_ranges(self):
        class NoAudio(Exception):
            pass

        class SubMaker:
            def __init__(self):
                self.cues = []

            def feed(self, msg):
                self.cues.append(SimpleNamespace(
                    start=timedelta(microseconds=msg['offset'] // 10),
                    end=timedelta(microseconds=(msg['offset'] + msg['duration']) // 10),
                    content=msg['text']))

            def get_srt(self):
                return repr([(cue.start, cue.end, cue.content) for cue in self.cues])

        root = Path(__file__).resolve().parents[1]
        script = root / 'tools/lla_tts/generate_lla_tts.py'
        main = runpy.run_path(str(root / 'run.py'))['main']
        edge = Mock(SubMaker=SubMaker)
        edge.exceptions.NoAudioReceived = NoAudio
        edge.exceptions.IncompleteAudio = NoAudio
        lrc = Mock()
        lrc.srt_to_lrc.side_effect = lambda srt, path: path.write_bytes(srt.read_bytes())
        check = Mock()

        def audit(mp3, **kwargs):
            report = mp3.with_suffix('.pauses.json')
            report.write_text(repr(kwargs), encoding='utf-8')
            return report

        check.audit_v1.side_effect = audit
        with patch.dict(sys.modules, {'srt_to_lrc': lrc}):
            tts = load_generator(script)
        plan = [(f'Segment {n}', 500) for n in range(1, 13)]
        calls = []
        failing = True

        def synth(text, path, *_args, **_kwargs):
            calls.append(text)
            path.write_bytes(b'partial audio')
            if failing and text == 'Segment 11':
                raise NoAudio('stream disconnected')
            # Distinct audio lengths and fractional-ms cue times detect offset drift.
            n = int(text.split()[-1])
            path.write_bytes(b'\x00\x10' * (2400 + n * 24))
            return SimpleNamespace(cues=[SimpleNamespace(
                start=timedelta(microseconds=123),
                end=timedelta(milliseconds=90), content=text)])

        def encode(*args, pcm):
            args[-1].write_bytes(pcm)

        module = SimpleNamespace(generate_v1_section=tts['generate_v1_section'])
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / 'extracted_lla.txt'
            source.write_text('Heading@@PHRASE0@@word\n' * 3, encoding='utf-8')

            def run(workspace, spec):
                with patch.dict(main.__globals__, {'ROOT': workspace, 'sleep': Mock()}), \
                        patch.object(sys, 'argv', ['run.py', '--gen-tts', str(source), '--section', spec]), \
                        redirect_stdout(StringIO()) as printed, redirect_stderr(StringIO()):
                    result = main()
                return result, printed.getvalue()

            with patch.dict(tts['synthesize_section'].__globals__, {
                'plan_section': lambda _source, section, **kwargs: (
                    f'Heading {section}', plan if section == 1 else []),
                'load_pauses': lambda *_: {500: b'\0' * 24000},
                'text_to_mp3': synth, 'decode_pcm': Path.read_bytes, 'ffmpeg': encode,
            }), patch.dict(sys.modules, {
                'aiohttp': Mock(ClientError=ConnectionError), 'edge_tts': edge,
                'check_lla_tts': check, 'generate_lla_tts': module,
            }), patch.object(sys, 'path', list(sys.path)), patch('time.sleep'):
                resumed = base / 'resumed'
                self.assertEqual(run(resumed, '1-2')[0], 1)
                self.assertEqual(calls, [text for text, _ in plan[:10]] + ['Segment 11'] * 3)
                self.assertFalse(list((resumed / 'build/LLA/TTS').rglob('*.mp3')))
                failing = False
                calls.clear()
                result, log = run(resumed, '1-3')
                self.assertEqual(result, 0)
                self.assertEqual(calls, ['Segment 11', 'Segment 12'])
                self.assertIn('across 2 attempted segment(s)', log)
                self.assertEqual(log.count('Reusing cached segment'), 10)
                clean = base / 'clean'
                calls.clear()
                self.assertEqual(run(clean, '1-3')[0], 0)
                self.assertEqual(calls, [text for text, _ in plan])
                for suffix in ('.mp3', '.lrc', '.srt', '.pauses.json', '.txt'):
                    a = next((resumed / 'build/LLA').rglob(f'0001-Heading 1{suffix}'))
                    b = next((clean / 'build/LLA').rglob(f'0001-Heading 1{suffix}'))
                    self.assertEqual(a.read_bytes(), b.read_bytes(), suffix)
                self.assertFalse(list((resumed / 'build/LLA/segment-checkpoints').rglob('*.zip')))
                # A final publish failure must not lose already validated speech.
                publish_failure = base / 'publish-failure'
                calls.clear()
                with patch.dict(tts['synthesize_section'].__globals__, {
                    'publish_section_outputs': Mock(side_effect=PermissionError('output busy')),
                }):
                    self.assertEqual(run(publish_failure, '1-2')[0], 1)
                self.assertEqual(calls, [text for text, _ in plan])
                self.assertEqual(len(list((publish_failure / 'build/LLA/segment-checkpoints').rglob('*.zip'))), 12)
                calls.clear()
                self.assertEqual(run(publish_failure, '1-3')[0], 0)
                self.assertEqual(calls, [])
                self.assertFalse(list((publish_failure / 'build/LLA/segment-checkpoints').rglob('*.zip')))

    def test_segment_checkpoint_validates_audio_metadata_and_settings(self):
        script = Path(__file__).resolve().parents[1] / 'tools/lla_tts/generate_lla_tts.py'
        with patch.dict(sys.modules, {'srt_to_lrc': Mock()}):
            tts = load_generator(script)
        directory = tts['checkpoint_directory']
        save = tts['save_segment_checkpoint']
        load = tts['load_segment_checkpoint']
        speech = b'\x00\x10' * 2400
        cues = [SimpleNamespace(start=timedelta(microseconds=123),
                                end=timedelta(milliseconds=90), content='First')]
        plan = [('First', 500)]
        with tempfile.TemporaryDirectory() as temporary, redirect_stdout(StringIO()):
            root = Path(temporary)
            cache = directory(root, 1, plan, True)
            path = cache / '0001.zip'
            save(path, speech, cues, 'First')
            self.assertEqual(load(path, 'First'), (speech, cues))
            self.assertIsNone(load(path, 'Different'))
            different_segment = cache / '0002.zip'
            different_segment.write_bytes(path.read_bytes())
            self.assertIsNone(load(different_segment, 'First'))
            for changed in (
                directory(root, 2, plan, True),
                directory(root, 1, [('Changed', 500)], True),
                directory(root, 1, [('First', 1000)], True),
                directory(root, 1, plan, False),
            ):
                self.assertNotEqual(cache, changed)
                self.assertIsNone(load(changed / path.name, 'First'))
            for key, value in (('use_voice', 'DifferentVoice'), ('TTS_RATE', '+0%'),
                               ('TTS_VOLUME', '+5%'), ('CHECKPOINT_VERSION', 2)):
                with patch.dict(directory.__globals__, {key: value}):
                    self.assertNotEqual(cache, directory(root, 1, plan, True))
            path.write_bytes(b'broken checkpoint')
            self.assertIsNone(load(path, 'First'))
            with self.assertRaisesRegex(ValueError, 'no audible PCM'):
                save(path, b'\0' * 4800, cues, 'First')
            self.assertEqual(path.read_bytes(), b'broken checkpoint')
            save(path, speech, cues, 'First')
            self.assertEqual(load(path, 'First'), (speech, cues))
            self.assertFalse(list(cache.glob('*.tmp')))

    def test_run_gen_tts_requires_a_positive_section_and_dispatches_v1(self):
        root = Path(__file__).resolve().parents[1]
        main = runpy.run_path(str(root / 'run.py'))['main']
        generator = Mock()
        source = Path('some folder/extracted_lla.txt')
        with patch.dict(sys.modules, {'generate_lla_tts': generator}), patch.object(sys, 'path', list(sys.path)):
            with patch.object(sys, 'argv', ['run.py', '--gen-tts', str(source), '--section', '100']):
                self.assertEqual(main(), 0)
            with redirect_stderr(StringIO()):
                for args in (['--gen-tts', str(source)], ['--gen-tts', str(source), '--section', '0'],
                             ['--section', '100', '--test']):
                    with self.subTest(args=args), patch.object(sys, 'argv', ['run.py', *args]):
                        with self.assertRaises(SystemExit) as error:
                            main()
                        self.assertEqual(error.exception.code, 2)
        generator.generate_v1_section.assert_called_once_with(
            source, 100, root / 'build/LLA', range_label=None,
            first_audio_wait={'seconds': 0.0, 'segments': 0})

    def test_run_gen_tts_section_range_is_inclusive_without_a_fixed_limit(self):
        root = Path(__file__).resolve().parents[1]
        main = runpy.run_path(str(root / 'run.py'))['main']
        generator = Mock()
        source = Path('extracted_lla.txt')
        sleeps_after = []
        pause = Mock(side_effect=lambda delay: sleeps_after.append(
            (generator.generate_v1_section.call_count, delay)))
        with patch.dict(main.__globals__, {'sleep': pause}), \
                patch.dict(sys.modules, {'generate_lla_tts': generator}), patch.object(sys, 'path', list(sys.path)):
            for spec, extra, expected, kwargs, expected_sleeps in [
                ('902-911', [], list(range(902, 912)), {'range_label': '0902-0911'}, []),
                ('902-912', [], list(range(902, 913)), {'range_label': '0902-0912'}, [(10, 60)]),
                ('902-912', ['--batch-break', '100'], list(range(902, 913)),
                 {'range_label': '0902-0912'}, [(10, 100)]),
                ('902-912', ['--batch-break', '0'], list(range(902, 913)), {'range_label': '0902-0912'}, []),
                ('902-1001', [], list(range(902, 1002)), {'range_label': '0902-1001'},
                 [(n, 60) for n in range(10, 100, 10)]),
                ('902-1002', [], list(range(902, 1003)), {'range_label': '0902-1002'},
                 [(n, 60) for n in range(10, 101, 10)]),
                ('1-4953', ['--batch-break', '0'], list(range(1, 4954)),
                 {'range_label': '0001-4953'}, []),
                ('902-902', [], [902], {}, []),
                ('902-902', ['--section-break', '10'], [902], {}, []),
                ('902-904', ['--section-break', '10'], [902, 903, 904],
                 {'range_label': '0902-0904'}, [(1, 10), (2, 10)]),
                ('902-912', ['--section-break', '10', '--batch-break', '300'], list(range(902, 913)),
                 {'range_label': '0902-0912'}, [(n, 10) for n in range(1, 10)] + [(10, 300)]),
                ('902-912', ['--section-break', '90'], list(range(902, 913)),
                 {'range_label': '0902-0912'}, [(n, 90) for n in range(1, 11)]),
                ('902-912', ['--section-break', '10', '--batch-break', '0'], list(range(902, 913)),
                 {'range_label': '0902-0912'}, [(n, 10) for n in range(1, 11)]),
            ]:
                with self.subTest(spec=spec, extra=extra), patch.object(
                    sys, 'argv', ['run.py', '--gen-tts', str(source), '--section', spec, *extra]
                ):
                    generator.reset_mock()
                    sleeps_after.clear()
                    self.assertEqual(main(), 0)
                    self.assertEqual(
                        [(call.args, call.kwargs) for call in generator.generate_v1_section.call_args_list],
                        [((source, n, root / 'build/LLA'), {'range_label': None, **kwargs,
                           'first_audio_wait': {'seconds': 0.0, 'segments': 0}}) for n in expected]
                    )
                    self.assertEqual(sleeps_after, expected_sleeps)
            gen_args = ['--gen-tts', str(source), '--section']
            invalid = [[*gen_args, spec] for spec in ('911-902', '0-2', '902-', '902-903-904')]
            for option in ('--section-break', '--batch-break'):
                invalid += [[*gen_args, '902-912', option, delay] for delay in ('-1', '1.5')]
                invalid += [['--test', option, '0']]
            for args in invalid:
                with self.subTest(args=args), redirect_stderr(StringIO()), patch.object(sys, 'argv', ['run.py', *args]):
                    generator.reset_mock()
                    with self.assertRaises(SystemExit) as error:
                        main()
                    self.assertEqual(error.exception.code, 2)
                    generator.generate_v1_section.assert_not_called()

    def test_run_gen_tts_summarizes_first_audio_wait_on_success_and_failure(self):
        root = Path(__file__).resolve().parents[1]
        main = runpy.run_path(str(root / 'run.py'))['main']
        tts = load_generator(root / 'tools/lla_tts/generate_lla_tts.py')
        argv = ['run.py', '--gen-tts', 'extracted_lla.txt', '--section', '1024-1025']
        for fails in (False, True):
            def generate(_source, section, _build, *, range_label, first_audio_wait):
                first_audio_wait['segments'] += 1
                timings = {'edge': 0.0}
                log = tts['log_tts_timing']
                if section == 1025:
                    with self.assertRaises(TimeoutError), log('no audio', timings, 'edge',
                                                              stream_timing={}, first_audio_wait=first_audio_wait):
                        raise TimeoutError
                    if fails:
                        raise RuntimeError('stopped')
                with log('got audio', timings, 'edge', stream_timing={'first_audio': 2.0},
                         first_audio_wait=first_audio_wait):
                    pass

            module = Mock(generate_v1_section=generate)
            clock = Mock(side_effect=lambda: next(ticks))
            ticks = iter(range(0, 24, 4))
            with self.subTest(fails=fails), patch.dict(sys.modules, {'generate_lla_tts': module}), \
                    patch.object(sys, 'argv', argv), patch.object(sys, 'path', list(sys.path)), \
                    patch('time.perf_counter', clock), redirect_stderr(StringIO()), redirect_stdout(StringIO()) as out:
                self.assertEqual(main(), int(fails))
            expected = '6.00s total, 3.00s' if fails else '8.00s total, 4.00s'
            self.assertIn(f'{expected} per segment across 2 attempted segment(s).', out.getvalue())
            self.assertEqual(out.getvalue().count('TTS first-audio wait (including retries):'), 1)

    def test_run_gen_tts_stops_after_section_validation_failure(self):
        root = Path(__file__).resolve().parents[1]
        main = runpy.run_path(str(root / 'run.py'))['main']
        generator = Mock()
        generator.generate_v1_section.side_effect = [None] * 9 + [ValueError('MP3 validation failed')]
        pause = Mock()
        argv = ['run.py', '--gen-tts', 'extracted_lla.txt', '--section', '902-922']
        with patch.dict(sys.modules, {'generate_lla_tts': generator}), patch.object(sys, 'path', list(sys.path)), \
                patch.object(sys, 'argv', argv), patch.dict(main.__globals__, {'sleep': pause}), \
                redirect_stderr(StringIO()) as stderr:
            self.assertEqual(main(), 1)
        self.assertEqual([call.args[1] for call in generator.generate_v1_section.call_args_list], list(range(902, 912)))
        pause.assert_not_called()
        self.assertIn('section 911', stderr.getvalue())
        self.assertIn('MP3 validation failed', stderr.getvalue())

    def test_v1_uses_physical_lines_and_skips_heading_only_sections(self):
        script = Path(__file__).resolve().parents[1] / 'tools/lla_tts/generate_lla_tts.py'
        with patch.dict(sys.modules, {'srt_to_lrc': Mock()}):
            tts = load_generator(script)
        with tempfile.TemporaryDirectory() as temporary, redirect_stdout(StringIO()) as printed:
            root = Path(temporary)
            source = root / 'extracted_lla.txt'
            source.write_text('Empty section\nSecond@@PHRASE2@@somebody\n', encoding='utf-8')
            build = root / 'build'
            tts['generate_v1_section'](source, 1, build)
            self.assertIn('Section 1 has no PHRASE entries', printed.getvalue())
            self.assertFalse(build.exists())
            title, plan = tts['plan_section'](source, 2, skip_empty=True)
            self.assertEqual(title, 'Second')
            self.assertTrue(plan[0][0].startswith('Topic 2: Second\n\nPhrase three:'))
            with self.assertRaisesRegex(ValueError, 'Section 3 does not exist'):
                tts['generate_v1_section'](source, 3, build)
            bad_name = source.with_name('other.txt')
            bad_name.write_bytes(source.read_bytes())
            with self.assertRaisesRegex(ValueError, 'Expected one of:'):
                tts['generate_v1_section'](bad_name, 2, build)

    def test_v1_keeps_extracted_input_in_its_own_output_directory(self):
        script = Path(__file__).resolve().parents[1] / 'tools/lla_tts/generate_lla_tts.py'
        with patch.dict(sys.modules, {'srt_to_lrc': Mock()}):
            generate = load_generator(script)['generate_v1_section']
        with tempfile.TemporaryDirectory() as temporary, redirect_stdout(StringIO()):
            root = Path(temporary)
            build = root / 'build'
            synthesize = Mock(return_value=None)
            with patch.dict(generate.__globals__, {'synthesize_section': synthesize}):
                for stem in ('extracted_lla',):
                    source = root / f'{stem}.txt'
                    source.touch()
                    generate(source, 100, build)
                    synthesize.assert_called_with(source, 100, build / 'segmented-mp3' / stem,
                                                  build / 'pause-mp3', keep_edge_silence=True,
                                                  delivery_dir=build / 'TTS' / stem, skip_empty=True,
                                                  name_from_title=True, first_audio_wait=None,
                                                  checkpoint_root=build / 'segment-checkpoints' / stem)
                    generate(source, 961, build, range_label='0961-0970')
                    synthesize.assert_called_with(source, 961, build / 'segmented-mp3' / stem,
                                                  build / 'pause-mp3', keep_edge_silence=True,
                                                  delivery_dir=build / 'TTS' / stem / '0961-0970',
                                                  skip_empty=True, name_from_title=True, first_audio_wait=None,
                                                  checkpoint_root=build / 'segment-checkpoints' / stem)

    def test_uncut_section_keeps_edge_silence_and_writes_separate_output(self):
        script = Path(__file__).resolve().parents[1] / "tools/lla_tts/generate_lla_tts.py"
        edge = Mock()
        edge.SubMaker.return_value.get_srt.return_value = ""
        lrc = Mock()
        lrc.srt_to_lrc.side_effect = lambda _, path: path.write_text('[00:00.000]First', encoding='utf-8')
        check = Mock()

        def audit(mp3, *, plan, inserted_at, expected_samples):
            self.assertEqual(plan, [("First", 500), ("Second", 2000)])
            self.assertEqual(inserted_at, [3 / 24, 10 / 24])
            self.assertEqual(expected_samples, 14)
            self.assertTrue(mp3.is_file())
            self.assertEqual(mp3.with_suffix(".lrc").read_text(encoding="utf-8"), '[00:00.000]First')
            report = mp3.with_suffix(".pauses.json")
            report.touch()
            return report

        check.audit_v1.side_effect = audit
        with patch.dict(sys.modules, {"edge_tts": edge, "srt_to_lrc": lrc}):
            synthesize = load_generator(script)["synthesize_section"]

        edge_pcm = b"\0\0\x20\0\0\0"
        pause_pcm = b"\0" * 8

        def encode(*args, pcm):
            args[-1].write_bytes(pcm)

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            delivery = output / 'delivery'
            original = output / "section-0001.mp3"
            original.write_bytes(b"existing pilot")
            trim = Mock(side_effect=AssertionError("Edge audio should be kept intact"))
            with patch.dict(synthesize.__globals__, {
                "plan_section": Mock(return_value=("A / B, C.", [("First", 500), ("Second", 2000)])),
                "load_pauses": Mock(return_value={500: pause_pcm, 2000: pause_pcm}),
                "text_to_mp3": Mock(return_value=Mock(cues=[])),
                "decode_pcm": Mock(return_value=edge_pcm),
                "trim_edge_silence": trim,
                "ffmpeg": encode,
            }), patch.dict(sys.modules, {"aiohttp": Mock(), "check_lla_tts": check, "edge_tts": edge}):
                synthesize(None, 1, output, output, keep_edge_silence=True, delivery_dir=delivery,
                           name_from_title=True)
            self.assertEqual(original.read_bytes(), b"existing pilot")
            self.assertEqual((delivery / "0001-A B, C..mp3").read_bytes(),
                             (edge_pcm + pause_pcm) * 2)
            self.assertEqual(sorted(path.name for path in delivery.iterdir()),
                             ["0001-A B, C..lrc", "0001-A B, C..mp3"])
            self.assertEqual((delivery / "0001-A B, C..lrc").read_text(encoding="utf-8"), '[00:00.000]First')
            self.assertTrue((output / "0001-A B, C..pauses.json").is_file())
            trim.assert_not_called()

    def test_edge_stream_error_reaches_the_segment_retry(self):
        script = Path(__file__).resolve().parents[1] / "tools/lla_tts/generate_lla_tts.py"
        edge = Mock()

        async def failing_stream():
            yield {"type": "audio", "data": b"partial"}
            raise TimeoutError("Edge stream timed out")

        edge.Communicate.return_value.stream.side_effect = failing_stream
        edge.Communicate.return_value.stream_sync.return_value = iter(())
        with patch.dict(sys.modules, {"edge_tts": edge, "srt_to_lrc": Mock()}):
            tts = load_generator(script)
        with tempfile.TemporaryDirectory() as temporary, patch.dict(sys.modules, {"edge_tts": edge}):
            output = Path(temporary) / "speech.mp3"
            with self.assertRaisesRegex(TimeoutError, "Edge stream timed out"):
                tts["text_to_mp3"]("test", output, None, "voice", "+0%", "+0%")

    def test_segment_plan_keeps_text_and_puts_pauses_after_field_contents(self):
        script = Path(__file__).resolve().parents[1] / "tools/lla_tts/generate_lla_tts.py"
        with patch.dict(sys.modules, {"edge_tts": Mock(), "srt_to_lrc": Mock()}):
            tts = load_generator(script)
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "source.txt"
            source.write_text(
                "Heading@@PHRASE0@@first@@EXAMPLE0@@First example."
                "@@THESPROPFORM0@@first form@@EXAMPLE1@@Second example."
                "@@EXAMPLE2@@Third example.@@PHRASE1@@second\n",
                encoding="utf-8",
            )
            _, plan = tts["plan_section"](source, 1)
            _, original = tts["read_n_lines_from_lla"](source, 1, 1)

        self.assertEqual([(text.splitlines()[-1], pause) for text, pause in plan], [
            ('first', 1500),
            ('First example.', 500),
            ('first form', 1000),
            ('Second example.', 500),
            ('Third example.', 500),
            ('second', 1500),
            ("That's all for this topic.", 2000),
        ])
        self.assertTrue(plan[0][0].startswith("Topic 1: Heading"))
        self.assertTrue(plan[1][0].startswith("Example one: \nFirst example."))
        self.assertEqual(plan[-1][0], "That's all for this topic.")
        self.assertEqual(" ".join(" ".join(text for text, _ in plan).split()),
                         " ".join(original.split()))

    def test_dry_run_writes_one_combined_text_without_synthesizing(self):
        script = Path(__file__).resolve().parents[1] / "tools/lla_tts/generate_lla_tts.py"
        with patch.dict(sys.modules, {"edge_tts": Mock(), "srt_to_lrc": Mock()}):
            job = load_generator(script)["do_the_job"]
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "source.txt"
            source.write_text(
                "First@@PHRASE0@@yes/no / maybe /sure/ never"
                "@@DEFINE@@used to answer@@THESPROPFORM0@@say yes"
                "@@GLOSS@@give an affirmative answer@@EXAMPLE0@@She said yes.\n"
                "Second@@PHRASE0@@24/7@@EXAMPLE0@@Cut it into 1/4-inch pieces."
                "@@EXAMPLE1@@Visit http://www.germany-tourism.de.\n",
                encoding="utf-8",
            )
            save_text = Mock()
            synthesize = Mock()
            with patch.dict(job.__globals__, {
                "dry_run": True, "input_txt": str(source), "start_topic_id": 1,
                "topics_per_file": 1, "file_num": 2, "max_topic_id": 2,
                "save_text": save_text, "text_to_mp3": synthesize,
            }), patch("os.makedirs"):
                job()
        save_text.assert_called_once_with(
            "build/LLA/generated_tts_merged.txt",
            "Topic 1: First\n\nPhrase one: \nyes or no or maybe or sure or never"
            "\n\nMeaning: used to answer\n\nPattern one: \nsay yes"
            "\nNote: \ngive an affirmative answer\n\nExample one: \nShe said yes. \n\n\n"
            "That's all for this topic.\n"
            "Topic 2: Second\n\nPhrase one: \ntwenty-four seven"
            "\n\nExample one: \nCut it into quarter-inch pieces."
            "\n\nExample two: \nVisit W W W dot Germany hyphen tourism dot D E. \n\n\n"
            "That's all for this topic.",
        )
        synthesize.assert_not_called()

    def test_srt_to_lrc_raises_on_missing_input(self):
        script = Path(__file__).resolve().parents[1] / "tools/lla_tts/srt_to_lrc.py"
        convert = runpy.run_path(str(script))["srt_to_lrc"]
        with tempfile.TemporaryDirectory() as temporary:
            missing = Path(temporary) / "missing.srt"
            lrc = Path(temporary) / "out.lrc"
            with self.assertRaises(FileNotFoundError):
                convert(missing, lrc)
            self.assertFalse(lrc.exists())

    def test_invalid_lla_markup_raises_value_error_instead_of_assertion(self):
        script = Path(__file__).resolve().parents[1] / "tools/lla_tts/generate_lla_tts.py"
        with patch.dict(sys.modules, {"edge_tts": Mock(), "srt_to_lrc": Mock()}):
            read_lla = load_generator(script)["read_n_lines_from_lla"]
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "extracted_lla.txt"
            for bad_line in ("Bad/@@PHRASE0@@x\n", "Bad@@PHRASE14@@x\n", "Bad@@VARIANT@@also x\n"):
                with self.subTest(bad_line=bad_line):
                    source.write_text(bad_line, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        read_lla(str(source), 1, 1)
