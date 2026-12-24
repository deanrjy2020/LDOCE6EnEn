import os
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / 'tools/lla_tts/azure_tts_backend.py'


class AzureTtsTests(unittest.TestCase):
    def make_sdk(self, *, canceled=False, words_only=False, boundary_text='A & B.'):
        sdk = Mock()
        sdk.SpeechSynthesisBoundaryType.Sentence = 'sentence'
        sdk.SpeechSynthesisBoundaryType.Word = 'word'
        synth = sdk.SpeechSynthesizer.return_value
        audio = b'test audio'
        result = SimpleNamespace(reason=sdk.ResultReason.SynthesizingAudioCompleted, audio_data=audio)

        def get_result():
            boundary = synth.synthesis_word_boundary.connect.call_args.args[0]
            boundary(SimpleNamespace(audio_offset=1000000, duration=timedelta(seconds=1),
                                     text=boundary_text, boundary_type='word'))
            if not words_only:
                boundary(SimpleNamespace(audio_offset=1000000, duration=timedelta(seconds=1),
                                         text=boundary_text, boundary_type='sentence'))
            synth.synthesizing.connect.call_args.args[0](SimpleNamespace(result=result))
            if canceled:
                return SimpleNamespace(reason='Canceled', cancellation_details=SimpleNamespace(error_code='TooManyRequests'))
            return result

        synth.speak_ssml_async.return_value.get.side_effect = get_result
        return sdk, synth

    def call_backend(self, sdk, output, timing):
        modules = {'azure': Mock(), 'azure.cognitiveservices': Mock(),
                   'azure.cognitiveservices.speech': sdk}
        modules['azure'].cognitiveservices = modules['azure.cognitiveservices']
        modules['azure.cognitiveservices'].speech = sdk
        with patch.dict(sys.modules, modules), patch.dict(os.environ, {'SPEECH_KEY': 'fake-key', 'SPEECH_REGION': 'westus2'}):
            return runpy.run_path(str(BACKEND))['plan_to_mp3'](
                [('A & B.', 500)], output, None, 'en-US-AndrewNeural', '-20%', '+0%', stream_timing=timing)

    def test_sentence_and_word_boundaries_and_ssml(self):
        for words_only in (False, True):
            with self.subTest(words_only=words_only), tempfile.TemporaryDirectory() as directory:
                sdk, synth = self.make_sdk(words_only=words_only)
                path = Path(directory) / 'speech.mp3'
                timing = {}
                result = self.call_backend(sdk, path, timing)
                self.assertEqual(path.read_bytes(), b'test audio')
                self.assertEqual(len(result.cues), 1)
                self.assertEqual(result.cues[0].start, timedelta(milliseconds=100))
                self.assertEqual(result.cues[0].end, timedelta(milliseconds=1100))
                self.assertEqual(result.cues[0].content, 'A & B.')
                ssml = synth.speak_ssml_async.call_args.args[0]
                self.assertNotIn('fake-key', ssml)
                root = ElementTree.fromstring(ssml)
                voice = list(root)[0]
                self.assertEqual(voice.attrib['name'], 'en-US-AndrewNeural')
                self.assertEqual(list(voice)[0].attrib['rate'], '-20%')
                self.assertEqual(list(voice)[0].text, 'A & B.')
                self.assertTrue({'first_audio', 'last_audio', 'stream_complete'} <= timing.keys())

    def test_xml_entities_in_returned_subtitles(self):
        with tempfile.TemporaryDirectory() as directory:
            sdk, _ = self.make_sdk(boundary_text='A &amp; B &lt; C &gt; D.')
            result = self.call_backend(sdk, Path(directory) / 'speech.mp3', {})
            self.assertEqual(result.cues[0].content, 'A & B < C > D.')
            self.assertEqual(result.word_cues[0].content, 'A & B < C > D.')

    def test_provider_specific_pause_plan(self):
        script = ROOT / 'tools/lla_tts/generate_lla_tts.py'
        with patch.object(sys, 'path', [str(script.parent), *sys.path]):
            tts = runpy.run_path(str(script))
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'extracted_lla.txt'
            source.write_text('Test@@PHRASE0@@test phrase@@DEFINE@@a test.@@THESPROPFORM0@@test form@@EXAMPLE0@@An example.\n',
                              encoding='utf-8')
            _, edge = tts['plan_section'](source, 1)
            _, azure = tts['plan_section'](source, 1, pause_after=tts['AZURE_PAUSE_AFTER'])
            self.assertEqual([p for _, p in edge], [1500, 1000, 500, 2000])
            self.assertEqual([p for _, p in azure], [2140, 1640, 675, 2000])
            self.assertEqual([t for t, _ in edge], [t for t, _ in azure])

    def test_single_ssml_request_with_breaks(self):
        sdk, synth = self.make_sdk()
        modules = {'azure': Mock(), 'azure.cognitiveservices': Mock(),
                   'azure.cognitiveservices.speech': sdk}
        modules['azure'].cognitiveservices = modules['azure.cognitiveservices']
        modules['azure.cognitiveservices'].speech = sdk
        with tempfile.TemporaryDirectory() as directory, patch.dict(sys.modules, modules), \
                patch.dict(os.environ, {'SPEECH_KEY': 'fake-key', 'SPEECH_REGION': 'westus2'}):
            path = Path(directory) / 'speech.mp3'
            runpy.run_path(str(BACKEND))['plan_to_mp3'](
                [('A & B.', 500), ('C < D.', 2000)], path, None,
                'en-US-AndrewNeural', '-20%', '+0%')
            synth.speak_ssml_async.assert_called_once()
            root = ElementTree.fromstring(synth.speak_ssml_async.call_args.args[0])
            prosody = list(list(root)[0])[0]
            self.assertEqual(prosody.text, 'A & B.')
            self.assertEqual([node.attrib['time'] for node in prosody], ['500ms', '2000ms'])
            self.assertEqual(prosody[0].tail, ' C < D.')
            self.assertEqual(path.read_bytes(), b'test audio')

    @unittest.skipUnless(shutil.which('ffmpeg'), 'FFmpeg not installed')
    def test_cli_offline_end_to_end(self):
        try:
            import edge_tts
        except ImportError:
            self.skipTest('TTS subtitle dependencies not installed')
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'extracted_lla.txt'
            source.write_text('Test@@PHRASE0@@test example@@DEFINE@@a test.\n', encoding='utf-8')
            main = runpy.run_path(str(ROOT / 'run.py'))['main']
            sdk, synth = self.make_sdk()
            tone = root / 'fake.mp3'
            subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-loglevel', 'error', '-f', 'lavfi',
                            '-i', 'sine=frequency=440:sample_rate=24000:duration=1',
                            '-ac', '1', '-c:a', 'libmp3lame', str(tone)], check=True)
            result = SimpleNamespace(reason=sdk.ResultReason.SynthesizingAudioCompleted, audio_data=tone.read_bytes())

            def get_result():
                ssml = synth.speak_ssml_async.call_args.args[0]
                spoken = ''.join(ElementTree.fromstring(ssml).itertext())
                synth.synthesis_word_boundary.connect.call_args.args[0](SimpleNamespace(
                    audio_offset=0, duration=timedelta(milliseconds=900),
                    text=spoken, boundary_type='sentence'))
                synth.synthesizing.connect.call_args.args[0](SimpleNamespace(result=result))
                return result

            synth.speak_ssml_async.return_value.get.side_effect = get_result
            modules = {'azure': Mock(), 'azure.cognitiveservices': Mock(),
                       'azure.cognitiveservices.speech': sdk}
            modules['azure'].cognitiveservices = modules['azure.cognitiveservices']
            modules['azure.cognitiveservices'].speech = sdk
            with patch.dict(sys.modules, modules), patch.dict(os.environ, {'SPEECH_KEY': 'fake-key', 'SPEECH_REGION': 'westus2'}), \
                    patch.dict(main.__globals__, {'ROOT': root}), patch.object(sys, 'path', [str(ROOT / 'tools/lla_tts'), str(ROOT / 'tools'), *sys.path]), \
                    patch.object(sys, 'argv', ['run.py', '--gen-tts', str(source), '--section', '1', '--tts-provider', 'azure']):
                original = synth.speak_ssml_async.return_value.get.side_effect
                synth.speak_ssml_async.return_value.get.side_effect = None
                synth.speak_ssml_async.return_value.get.return_value = SimpleNamespace(
                    reason='Canceled', cancellation_details=SimpleNamespace(error_code='TooManyRequests'))
                self.assertEqual(main(), 1)
                synth.speak_ssml_async.assert_called_once()
                self.assertFalse((root / 'build/LLA-azure/TTS/extracted_lla/0001-Test.mp3').exists())
                synth.speak_ssml_async.return_value.get.side_effect = original
                self.assertEqual(main(), 0)
            self.assertEqual(synth.speak_ssml_async.call_count, 2)
            out = root / 'build/LLA-azure/TTS/extracted_lla'
            self.assertGreater((out / '0001-Test.mp3').stat().st_size, 0)
            self.assertIn('Topic 1: Test', (out / '0001-Test.lrc').read_text())
            self.assertFalse((root / 'build/LLA').exists())

    def test_cancellation_does_not_publish_partial_audio(self):
        sdk, synth = self.make_sdk(canceled=True)
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'speech.mp3'
            with self.assertRaisesRegex(RuntimeError, 'TooManyRequests'):
                self.call_backend(sdk, output, {})
            self.assertFalse(output.exists())
            synth.speak_ssml_async.assert_called_once()

    def test_missing_credentials_fails_without_sdk_or_file(self):
        with patch.dict(os.environ, {}, clear=True), tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'speech.mp3'
            with self.assertRaisesRegex(RuntimeError, 'SPEECH_KEY'):
                runpy.run_path(str(BACKEND))['plan_to_mp3']([('A', 500)], output, None, 'voice', '-20%', '+0%')
            self.assertFalse(output.exists())

    def test_cli_azure_parameter_and_output_isolation(self):
        main = runpy.run_path(str(ROOT / 'run.py'))['main']
        generator = Mock()
        with patch.dict(sys.modules, {'generate_lla_tts': generator}), patch.object(sys, 'path', list(sys.path)), \
                patch.object(sys, 'argv', ['run.py', '--gen-tts', 'extracted_lla.txt', '--section', '100', '--tts-provider', 'azure']):
            self.assertEqual(main(), 0)
        self.assertEqual(generator.generate_v1_section.call_args.kwargs['provider'], 'azure')
        script = ROOT / 'tools/lla_tts/generate_lla_tts.py'
        with patch.object(sys, 'path', [str(script.parent), *sys.path]):
            generate = runpy.run_path(str(script))['generate_v1_section']
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'extracted_lla.txt'
            source.touch()
            synthesize = Mock(return_value=None)
            with patch.dict(generate.__globals__, {'synthesize_azure_section': synthesize}):
                generate(source, 100, root / 'LLA', provider='azure')
            self.assertEqual(synthesize.call_args.args[2], root / 'LLA-azure/segmented-mp3/extracted_lla')
            self.assertEqual(synthesize.call_args.args[3], root / 'LLA-azure/TTS/extracted_lla')
