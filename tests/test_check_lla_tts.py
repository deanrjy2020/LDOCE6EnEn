from array import array
from contextlib import redirect_stderr
from io import StringIO
import json
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch


audit = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'tools/lla_tts/check_lla_tts.py'))


class CheckLlaTtsTests(unittest.TestCase):
    def test_long_pause_warns_and_preserves_the_report(self):
        with tempfile.TemporaryDirectory() as temporary:
            mp3 = Path(temporary) / '0001-A price..mp3'
            mp3.with_suffix('.srt').write_text(
                '1\n00:00:00,000 --> 00:00:00,100\nFirst\n', encoding='utf-8',
            )
            mp3.with_suffix('.lrc').write_text('[00:00.000]First', encoding='utf-8')
            for pause_ms, should_warn in [(2000, False), (2001, True)]:
                with self.subTest(pause_ms=pause_ms):
                    samples = array('h', [3000] * 2400 + [0] * (pause_ms * 24))
                    warnings = StringIO()
                    with patch('subprocess.check_output', return_value=samples.tobytes()), redirect_stderr(warnings):
                        report_path = audit['audit_v1'](mp3, plan=[('First', 500)], inserted_at=[100],
                                                       expected_samples=len(samples))
                    self.assertEqual(report_path.name, '0001-A price..pauses.json')
                    report = json.loads(report_path.read_text(encoding='utf-8'))
                    self.assertEqual(report['expected_sample_count'], len(samples))
                    self.assertEqual(report['decoded_sample_count'], len(samples))
                    self.assertEqual(report['level_warnings'], [])
                    self.assertEqual(report['long_pause_extra_ms'], 1500)
                    self.assertEqual(len(report['long_pause_warnings']), int(should_warn))
                    if should_warn:
                        self.assertEqual(report['long_pause_warnings'][0]['measured_ms'], 2001)
                        self.assertIn('0001-A price. segment 1 at 00:00.100', warnings.getvalue())
                    else:
                        self.assertEqual(warnings.getvalue(), '')

    def test_strict_decode_rejects_truncation_against_saved_assembly_length(self):
        with tempfile.TemporaryDirectory() as temporary:
            mp3 = Path(temporary) / 'pilot.mp3'
            mp3.with_suffix('.pauses.json').write_text('{"expected_sample_count": 2400}', encoding='utf-8')
            pcm = array('h', [3000] * 1824).tobytes()
            with patch('subprocess.check_output', return_value=pcm) as decode:
                with self.assertRaisesRegex(ValueError, 'assembled 2400 samples, decoded 1824'):
                    audit['audit_v1'](mp3, plan=[('Pilot', 500)])
            self.assertIn('-xerror', decode.call_args.args[0])
            self.assertIn('explode', decode.call_args.args[0])

    def test_levels_ignore_quiet_windows_and_flag_unusually_quiet_loud_or_clipped_audio(self):
        samples = array('h')
        pauses = []
        for segment, amplitude in enumerate([3000, 400, 3000, 15000], 1):
            samples.extend([amplitude] * 480)
            if segment == 4:
                samples[-1] = 32767
            samples.extend([0] * 480)
            samples.extend([amplitude] * 480)
            quiet_start = len(samples) / 24
            samples.extend([0] * 2400)
            pauses.append({'segment': segment, 'quiet_start_ms': quiet_start, 'quiet_end_ms': len(samples) / 24})
        levels, warnings = audit['measure_audio_levels'](samples, pauses)
        self.assertEqual(levels[0]['active_rms_dbfs'], -20.77)
        self.assertEqual(levels[0]['active_rms_dbfs'], levels[2]['active_rms_dbfs'])
        self.assertEqual([entry['segment'] for entry in warnings], [2, 4])
        self.assertIn('quiet speech', warnings[0]['issues'][0])
        self.assertIn('loud speech', warnings[1]['issues'][0])
        self.assertEqual(warnings[1]['clipped_samples'], 1)

    def test_reads_natural_silence_and_rejects_missing_inserted_pause(self):
        plan = [('First', 500), ('Second', 500)]
        groups = [[(0, 100, 'First')], [(680, 760, 'Second')]]
        samples = array('h', [500] * 2400 + [0] * 14400 + [500] * 2400 + [0] * 12000)
        measure = audit['measure_pauses']

        exact = measure(samples, plan, groups, [150, 800])
        historical = measure(samples, plan, groups, None)
        self.assertEqual([gap['measured_ms'] for gap in exact], [600, 500])
        self.assertEqual(exact, historical)

        interrupted = samples[:]
        interrupted[400 * 24] = 2000
        with self.assertRaisesRegex(ValueError, 'Segment 1: expected one quiet interval'):
            measure(interrupted, plan, groups, [150, 800])
        with self.assertRaisesRegex(ValueError, 'Segment 1: pause .* shorter'):
            measure(samples, [('First', 800), plan[1]], groups, None)
        shifted = [groups[0], [(1200, 1250, 'Second')]]
        with self.assertRaisesRegex(ValueError, 'Segment 2: subtitle falls outside'):
            measure(samples, plan, shifted, [150, 800])

    def test_lrc_must_match_srt_and_cover_planned_text(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary) / 'pilot'
            srt = base.with_suffix('.srt')
            srt.write_text(
                '1\n00:00:00,050 --> 00:00:00,120\nFirst\n\n'
                '2\n00:00:01,050 --> 00:00:01,200\nSecond\n', encoding='utf-8',
            )
            lrc = base.with_suffix('.lrc')
            lrc.write_text('[00:00.050]First\n[00:01.050]Second', encoding='utf-8')
            cues = audit['read_subtitles'](srt, lrc, 2000)
            samples = array('h', [500] * 48000)
            audit['check_cue_audio'](samples, cues)
            samples[1050 * 24:1200 * 24] = array('h', [0] * (150 * 24))
            with self.assertRaisesRegex(ValueError, 'cue 2 falls entirely in silence'):
                audit['check_cue_audio'](samples, cues)
            groups = audit['group_cues']([('First', 500), ('Second', 2000)], cues)
            self.assertEqual(groups, [[cues[0]], [cues[1]]])
            with self.assertRaisesRegex(ValueError, 'does not cover segment 2'):
                audit['group_cues']([('First', 500), ('Repeat', 2000)], cues)

            lrc.write_text('[00:00.050]First\n[00:01.150]Second', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'LRC cue 2 differs'):
                audit['read_subtitles'](srt, lrc, 2000)
