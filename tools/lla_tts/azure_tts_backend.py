"""Azure Speech adapter. Keep credentials outside the repository."""

import os
import time
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
from xml.sax.saxutils import escape, quoteattr, unescape


def plan_to_mp3(plan, output_mp3, output_srt, voice, rate, volume, *, stream_timing=None):
    """Send one SSML request for a whole section, including its planned pauses."""
    body = ' '.join(f'{escape(text)}<break time="{pause}ms"/>' for text, pause in plan)
    return _synthesize(body, output_mp3, output_srt, voice, rate, volume,
                       stream_timing=stream_timing)


def _synthesize(body, output_mp3, output_srt, voice, rate, volume, *, stream_timing=None):
    key = os.environ.get('SPEECH_KEY')
    region = os.environ.get('SPEECH_REGION')
    if not key or not region:
        raise RuntimeError('Azure TTS requires SPEECH_KEY and SPEECH_REGION environment variables')
    try:
        import azure.cognitiveservices.speech as sdk
    except ImportError as error:
        raise RuntimeError('Azure Speech SDK is missing. Run: python -m pip install azure-cognitiveservices-speech') from error

    config = sdk.SpeechConfig(subscription=key, region=region)
    config.set_speech_synthesis_output_format(sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3)
    config.set_property(sdk.PropertyId.SpeechServiceResponse_RequestSentenceBoundary, 'true')
    synthesizer = sdk.SpeechSynthesizer(speech_config=config, audio_config=None)
    sentences = []
    words = []
    started = time.perf_counter()

    def boundary(event):
        start = timedelta(microseconds=event.audio_offset / 10)
        if event.duration > timedelta(0):
            cue = SimpleNamespace(start=start, end=start + event.duration, content=unescape(event.text))
            if event.boundary_type == sdk.SpeechSynthesisBoundaryType.Sentence:
                sentences.append(cue)
            elif event.boundary_type == sdk.SpeechSynthesisBoundaryType.Word:
                words.append(cue)

    def audio(event):
        if stream_timing is not None and event.result.audio_data:
            elapsed = time.perf_counter() - started
            stream_timing.setdefault('first_audio', elapsed)
            stream_timing['last_audio'] = elapsed

    synthesizer.synthesis_word_boundary.connect(boundary)
    synthesizer.synthesizing.connect(audio)
    ssml = (
        '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">'
        f'<voice name={quoteattr(voice)}><prosody rate={quoteattr(rate)} volume={quoteattr(volume)}>'
        f'{body}</prosody></voice></speak>'
    )
    if len(ssml.encode("utf-8")) > 64 * 1024:
        raise ValueError("Azure SSML exceeds the 64 KB request limit")
    try:
        result = synthesizer.speak_ssml_async(ssml).get()
    except Exception as error:
        # SDK exceptions may contain connection details. Do not log credentials.
        raise RuntimeError(f'Azure Speech SDK request failed ({type(error).__name__})') from None
    finally:
        synthesizer.synthesis_word_boundary.disconnect_all()
        synthesizer.synthesizing.disconnect_all()
    if result.reason != sdk.ResultReason.SynthesizingAudioCompleted:
        details = result.cancellation_details
        code = getattr(details, 'error_code', None)
        raise RuntimeError(f'Azure Speech synthesis canceled ({code or result.reason}); check quota and credentials')
    if not result.audio_data:
        raise RuntimeError('Azure Speech returned no audio')
    if stream_timing is not None:
        stream_timing['stream_complete'] = time.perf_counter() - started
    cues = sorted(sentences or words, key=lambda cue: cue.start)
    if not cues:
        raise RuntimeError('Azure Speech returned no subtitle boundaries')
    Path(output_mp3).write_bytes(result.audio_data)
    if output_srt is not None:
        from edge_tts import SubMaker
        submaker = SubMaker()
        for cue in cues:
            submaker.feed({'type': 'SentenceBoundary', 'offset': round(cue.start / timedelta(microseconds=1)) * 10,
                           'duration': round((cue.end - cue.start) / timedelta(microseconds=1)) * 10,
                           'text': cue.content})
        Path(output_srt).write_text(submaker.get_srt(), encoding='utf-8')
    return SimpleNamespace(cues=cues, word_cues=sorted(words, key=lambda cue: cue.start))
