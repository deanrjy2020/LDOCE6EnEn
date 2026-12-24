#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import time
import asyncio
import re
import argparse
import hashlib
import json
from array import array
from contextlib import contextmanager
from datetime import timedelta
from pathlib import Path
from shutil import copyfile, rmtree
import subprocess
import sys
from tempfile import NamedTemporaryFile, TemporaryDirectory, mkdtemp
from types import SimpleNamespace
from zipfile import BadZipFile, ZipFile

TOOLS_DIR = Path(__file__).resolve().parents[1]
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from fsutil import move_with_retry
import srt_to_lrc

'''

python -m pip install --upgrade edge-tts

run: python tools/lla_tts/generate_lla_tts.py
V1: python run.py --gen-tts build/LLA/extracted_lla.txt --section 1
'''

#================================================
# 每个mp3 5个topic, 固定
topics_per_file = 1
max_topic_id = 4953

# started with 1, 1 ~ 4953 
start_topic_id = 1
# 每次生成20个文件, 20*5 = 100个topic
file_num = 1

# Dry run 只生成一个合并的 TTS 文本.
dry_run = True
if dry_run:
    start_topic_id = 1
    file_num = max_topic_id # max file num

input_txt = "dictionary/lla/extracted_lla.txt"
use_voice = "en-US-AndrewNeural"
#use_voice = "en-US-GuyNeural"
#use_voice = "en-US-BrianNeural"
#use_voice = "en-US-ChristopherNeural"
#use_voice = "en-US-EricNeural"
#use_voice = "en-US-RogerNeural"
#use_voice = "en-US-SteffanNeural"

debug_replacement_cnt = 0

NEW_LINE = '\n'
#BEFORE_PHRASE_BREAK = '<break time="1s"/>'
BEFORE_PHRASE_BREAK = '\n\n'
BEFORE_DEFINE_BREAK = '\n\n'
BEFORE_THESPROPFORM_BREAK = '\n\n'
BEFORE_GLOSS_BREAK = '\n'
BEFORE_VARIANT_BREAK = '\n'
BEFORE_EXAMPLE_BREAK = '\n\n'
END_SECTION_BREAK = '\n\n'
SECTION_FOOTER = "That's all for this topic."
PAUSE_AFTER = {"PHRASE": 1500, "THESPROPFORM": 1000, "EXAMPLE": 500}
AZURE_PAUSE_AFTER = {"PHRASE": 2140, "THESPROPFORM": 1640, "EXAMPLE": 675}
PAUSE_AFTER_TOPIC = 2000
PAUSE_MARKER = '\x1e'
SAMPLE_RATE = 24000
TTS_RATE = "-20%"
TTS_VOLUME = "+0%"
CHECKPOINT_VERSION = 1
V1_INPUT_NAMES = ('extracted_lla.txt',)


def add_pause_markers(line, *, pause_after=PAUSE_AFTER):
    fields = re.split(r"(?=@@(?:PHRASE\d+|THESPROPFORM\d+|EXAMPLE\d+|DEFINE|GLOSS|VARIANT)@@)", line)
    marked = [fields[0]]
    for field in fields[1:]:
        tag = field.split('@@', 2)[1].rstrip('0123456789')
        marked.append(field)
        pause = pause_after.get(tag, 0)
        if pause:
            marked.append(f'{PAUSE_MARKER}{pause}{PAUSE_MARKER}')
    return ''.join(marked)

NUM_WORDS = [
    "one", "two", "three", "four", "five", "six", "seven",
    "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen"
]

def _replace_indexed_tag(line: str, tag: str, label: str, before_break: str, max_index: int, line_num: int) -> str:
    def repl(match):
        idx = int(match.group(1))
        if not 0 <= idx <= max_index:
            raise ValueError(f"{label.lower()} index out of range at line {line_num}: {idx}")
        return f"{before_break}{label} {NUM_WORDS[idx]}: {NEW_LINE}"

    replaced = re.sub(rf"@@{tag}(\d+)@@", repl, line)
    if re.search(rf"@@{tag}\d+@@", replaced):
        raise ValueError(f"Unreplaced @@{tag} tag at line {line_num}: {replaced}")
    return replaced


def read_n_lines_from_lla(path: str, start_line: int, n: int, *, mark_pauses=False, pause_after=PAUSE_AFTER) -> tuple[str, str]:
    """
    Read n lines starting from start_line (1-based index).
    Return (raw_text, processed_text)
    """
    raw_lines = []
    processed_lines = []

    with open(path, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, start=1):
            if line_num < start_line:
                continue
            if len(raw_lines) >= n:
                break

            raw_line = line.rstrip('\n')
            raw_lines.append(raw_line)

            line = raw_line

            # 唯一一处'/@@'情况, 本来就是小bug, / 不应该有的. todo, 在L6里面修正
            #line = line.replace("most hated man./@@", "most hated man.@@")
            if '@@/' in line or '/@@' in line:
                raise ValueError(f"Unexpected slash next to @@ marker at line {line_num}: {line}")
            line = re.sub(r"\b24/7\b", "twenty-four seven", line)
            line = re.sub(r"\b1/4-inch\b", "quarter-inch", line)
            line = line.replace("http://www.germany-tourism.de", "W W W dot Germany hyphen tourism dot D E")
            # 替换 / 为 or
            line = re.sub(r" ?/ ?", " or ", line)
            if "/" in line:
                raise ValueError(f"Unreplaced slash at line {line_num}: {line}")
            if mark_pauses:
                line = add_pause_markers(line, pause_after=pause_after)

            # 替换 PHRASE<n> (最多 14 个, 即 0 ~ 13)
            line = _replace_indexed_tag(line, "PHRASE", "Phrase", BEFORE_PHRASE_BREAK, 13, line_num)

            # 替换 VARIANT
            # 先处理已经带 also 的情况，避免重复
            if '@@VARIANT@@also' in line:
                raise ValueError(f"Unexpected '@@VARIANT@@also' at line {line_num}: {line}")
            # 再处理普通 VARIANT，统一加 also
            line = line.replace("@@VARIANT@@", f"{BEFORE_VARIANT_BREAK}Also: {NEW_LINE}")

            # 替换 DEFINE
            line = line.replace("@@DEFINE@@", f"{BEFORE_DEFINE_BREAK}Meaning: ")

            # 替换 EXAMPLE<n>
            line = _replace_indexed_tag(line, "EXAMPLE", "Example", BEFORE_EXAMPLE_BREAK, 7, line_num)

            # 替换 THESPROPFORM<n>
            line = _replace_indexed_tag(line, "THESPROPFORM", "Pattern", BEFORE_THESPROPFORM_BREAK, 10, line_num)

            # 替换 GLOSS
            line = line.replace("@@GLOSS@@", f"{BEFORE_GLOSS_BREAK}Note: {NEW_LINE}")

            # todo, 后面修正派生词后用Form (词形变化)

            # line_num = topic id
            processed_lines.append(f"Topic {line_num}: {line} {END_SECTION_BREAK}")
    
    processed_lines.append(SECTION_FOOTER)
    return (
        "\n".join(raw_lines),
        "\n".join(processed_lines),
        )

def save_text(path: str, text: str):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

'''
examples:
https://github.com/rany2/edge-tts/blob/master/examples/sync_audio_streaming_with_predefined_voice_subtitles.py

https://blog.csdn.net/qq_37292005/article/details/148950758
'''
#async def text_to_mp3(
def text_to_mp3(
    text: str,
    output_mp3: str,
    output_srt: str | None,
    voice: str,
    rate: str,
    volume: str,
    *,
    stream_timing: dict | None = None,
):
    """
    Convert text to speech using Edge TTS and save as mp3.
    """
    import edge_tts

    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
        rate=rate,
        volume=volume,
    )

    submaker = edge_tts.SubMaker()
    async def save_audio():
        with open(output_mp3, "wb") as file:
            started = time.perf_counter()
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    if stream_timing is not None:
                        elapsed = time.perf_counter() - started
                        stream_timing.setdefault('first_audio', elapsed)
                        stream_timing['last_audio'] = elapsed
                    file.write(chunk["data"])
                elif chunk["type"] in ("WordBoundary", "SentenceBoundary"):
                    submaker.feed(chunk)
            if stream_timing is not None:
                stream_timing['stream_complete'] = time.perf_counter() - started

    asyncio.run(save_audio())
    if output_srt is not None:
        save_text(output_srt, submaker.get_srt())
    return submaker
    # await communicate.save(
    #     output_mp3
    # )


def plan_section(source, section, *, skip_empty=False, pause_after=PAUSE_AFTER):
    raw, text = read_n_lines_from_lla(source, section, 1, mark_pauses=True, pause_after=pause_after)
    if not raw and (not skip_empty or text == SECTION_FOOTER):
        raise ValueError(f'Section {section} does not exist in {source}')
    title = raw.split('@@', 1)[0]
    if skip_empty and not re.search(r'@@PHRASE\d+@@', raw):
        return title, []
    parts = text.split(PAUSE_MARKER)
    return title, list(zip(
        (part.strip() for part in parts[::2]),
        [*(int(part) for part in parts[1::2]), PAUSE_AFTER_TOPIC],
        strict=True,
    ))


def ffmpeg(*args, pcm=None):
    return subprocess.run(
        ['ffmpeg', '-nostdin', '-hide_banner', '-loglevel', 'error', '-y', *args],
        input=pcm, stdout=subprocess.PIPE, check=True,
    ).stdout


def decode_pcm(mp3):
    return ffmpeg('-xerror', '-err_detect', 'explode', '-i', mp3,
                  '-f', 's16le', '-ar', str(SAMPLE_RATE), '-ac', '1', 'pipe:1')


def load_pauses(cache, temporary):
    cache.mkdir(parents=True, exist_ok=True)
    pauses = {}
    for ms in sorted({*PAUSE_AFTER.values(), PAUSE_AFTER_TOPIC}):
        path = cache / f'pause-{ms}ms.mp3'
        if not path.exists():
            staged = temporary / path.name
            ffmpeg('-f', 'lavfi', '-i', f'anullsrc=r={SAMPLE_RATE}:cl=mono',
                   '-t', str(ms / 1000), '-c:a', 'libmp3lame', staged)
            staged.replace(path)
        pcm = decode_pcm(path)
        if len(pcm) != 2 * SAMPLE_RATE * ms // 1000 or any(pcm):
            raise ValueError(f'Invalid silence asset: {path}')
        pauses[ms] = pcm
    return pauses


def trim_edge_silence(pcm):
    samples = array('h', pcm)
    # Keep 15 ms around quiet speech edges so trimming does not clip consonants.
    first = next((i for i, sample in enumerate(samples) if abs(sample) > 16), None)
    if first is None:
        raise ValueError('Edge returned a silent speech segment')
    last = len(samples) - next(i for i, sample in enumerate(reversed(samples)) if abs(sample) > 16)
    guard = 15 * SAMPLE_RATE // 1000
    start = max(first - guard, 0)
    return pcm[start * 2:(last + guard) * 2], start


def publish_section_outputs(outputs, lock):
    try:
        lock.touch(exist_ok=False)
    except FileExistsError as error:
        raise RuntimeError(f'Another process is publishing this section: {lock}') from error

    backup_dir = None
    backups = {}
    preserve_backups = False
    try:
        backup_dir = Path(mkdtemp(dir=lock.parent, prefix='.tts-previous-'))
        for _, target in outputs:
            if os.path.lexists(target):
                if target.is_symlink() or not target.is_file():
                    raise ValueError(f'Expected a regular output file: {target}')
                backups[target] = backup_dir / target.name
                copyfile(target, backups[target])

        published = []
        try:
            for staged, target in outputs:
                move_with_retry(staged, target, replace=True)
                published.append(target)
        except BaseException as error:
            unrestored = []
            for target in reversed(published):
                try:
                    if target in backups:
                        move_with_retry(backups[target], target, replace=True)
                    else:
                        target.unlink()
                except OSError as restore_error:
                    unrestored.append(str(restore_error))
            if unrestored:
                preserve_backups = True
                raise RuntimeError(f'Could not restore section outputs. Backups are in {backup_dir}. '
                                   f'{" | ".join(unrestored)}') from error
            raise
    finally:
        try:
            if backup_dir is not None and not preserve_backups:
                for backup in backups.values():
                    backup.unlink(missing_ok=True)
                backup_dir.rmdir()
        finally:
            lock.unlink()


@contextmanager
def log_tts_timing(label, totals, phase, *, report=False, stream_timing=None, first_audio_wait=None):
    started = time.perf_counter()
    result = 'ok'
    try:
        yield
    except BaseException as error:
        result = f'failed ({type(error).__name__})'
        raise
    finally:
        elapsed = time.perf_counter() - started
        totals[phase] += elapsed
        if first_audio_wait is not None and stream_timing is not None:
            first_audio_wait['seconds'] += stream_timing.get('first_audio', elapsed)
        if report or result != 'ok':
            details = ''
            if stream_timing is not None:
                first = stream_timing.get('first_audio')
                last = stream_timing.get('last_audio')
                completed = stream_timing.get('stream_complete')
                first_value = f'{first:.2f}s' if first is not None else 'n/a'
                last_value = f'{last:.2f}s' if last is not None and completed is not None else 'n/a'
                complete_value = f'{completed:.2f}s' if completed is not None else 'n/a'
                details = (f', first audio {first_value}, last audio {last_value}, '
                           f'stream complete {complete_value}')
            print(f'TTS timing: {label}: {elapsed:.2f}s, {result}{details}', flush=True)


def checkpoint_directory(root, section, plan, keep_edge_silence):
    # Independent of the command's section range and final delivery directory.
    settings = [CHECKPOINT_VERSION, section, plan, use_voice, TTS_RATE, TTS_VOLUME,
                '+0Hz', SAMPLE_RATE, 's16le-mono', keep_edge_silence]
    fingerprint = hashlib.sha256(json.dumps(settings, ensure_ascii=False).encode('utf-8')).hexdigest()
    return root / f'{section:04d}' / fingerprint


def validate_segment(speech, cues, text):
    if not speech or len(speech) % 2 or not any(abs(sample) > 130 for sample in array('h', speech)):
        raise ValueError('Segment has no audible PCM')
    def normalize(value):
        return re.sub(r'\W+', '', value.casefold())

    duration = timedelta(seconds=(len(speech) // 2) / SAMPLE_RATE)
    if any(not isinstance(cue.content, str) for cue in cues):
        raise ValueError('Invalid segment subtitle text')
    # Match the assembly path: ignore cues outside the decoded speech interval.
    audible_cues = [cue for cue in cues if max(timedelta(0), cue.start) < min(cue.end, duration)]
    if not audible_cues or normalize(''.join(cue.content for cue in audible_cues)) != normalize(text):
        raise ValueError('Segment subtitles are incomplete or invalid')


def load_segment_checkpoint(path, text):
    try:
        with ZipFile(path) as archive:
            speech = archive.read('speech.pcm')
            metadata = json.loads(archive.read('cues.json'))
        if metadata['key'] != path.parent.name or metadata['segment'] != path.name:
            raise ValueError('Checkpoint identity mismatch')
        cues = [SimpleNamespace(start=timedelta(microseconds=start),
                                end=timedelta(microseconds=end), content=content)
                for start, end, content in metadata['cues']]
        validate_segment(speech, cues, text)
        return speech, cues
    except FileNotFoundError:
        return None
    except (BadZipFile, ValueError, TypeError, KeyError, OverflowError, EOFError, RuntimeError) as error:
        print(f'Ignoring invalid segment checkpoint {path.name}: {error}', flush=True)
        return None


def save_segment_checkpoint(path, speech, cues, text):
    validate_segment(speech, cues, text)
    microsecond = timedelta(microseconds=1)
    metadata = {'key': path.parent.name, 'segment': path.name,
                'cues': [(cue.start // microsecond, cue.end // microsecond, cue.content) for cue in cues]}
    path.parent.mkdir(parents=True, exist_ok=True)
    # One atomic file contains both decoded audio and exact (unrounded) cue times.
    staged = None
    try:
        with NamedTemporaryFile(dir=path.parent, prefix='.segment-', suffix='.tmp', delete=False) as stream:
            staged = Path(stream.name)
            with ZipFile(stream, 'w') as archive:
                archive.writestr('speech.pcm', speech)
                archive.writestr('cues.json', json.dumps(metadata, ensure_ascii=False))
            stream.flush()
            os.fsync(stream.fileno())
        move_with_retry(staged, path, replace=True)
    finally:
        if staged is not None:
            staged.unlink(missing_ok=True)


def synthesize_section(source, section, output, pause_cache, *, plan_only=False, keep_edge_silence=False,
                       delivery_dir=None, skip_empty=False, name_from_title=False, first_audio_wait=None,
                       checkpoint_root=None):
    title, plan = plan_section(source, section, skip_empty=skip_empty)
    if not plan:
        return None
    if name_from_title:
        filename_title = re.sub(r' */ *', ' ', title)
        if not filename_title.strip() or re.search(r'[<>:"\\|?*\x00-\x1f]', filename_title):
            raise ValueError(f'Section {section} title cannot be used as a filename: {title!r}')
        name = f'{section:04d}-{filename_title}'
    else:
        name = f'section-{section:04d}'
        if keep_edge_silence:
            name += '-uncut'
    output.mkdir(parents=True, exist_ok=True)
    plan_text = '\n\n'.join(
        f'[Segment {index}, {pause} ms after]\n{text}'
        for index, (text, pause) in enumerate(plan, 1)
    ) + '\n'
    if plan_only:
        save_text(output / f'{name}.txt', plan_text)
        return

    try:
        import edge_tts
    except ModuleNotFoundError as error:
        if error.name != 'edge_tts':
            raise
        raise RuntimeError('Edge TTS is missing. Run: python -m pip install --upgrade edge-tts') from error
    from aiohttp import ClientError
    no_audio = edge_tts.exceptions.NoAudioReceived
    incomplete_audio = getattr(edge_tts.exceptions, 'IncompleteAudio', no_audio)
    retryable = (ClientError, TimeoutError, no_audio, incomplete_audio, subprocess.CalledProcessError)

    checkpoint = (checkpoint_directory(checkpoint_root, section, plan, keep_edge_silence)
                  if checkpoint_root is not None else None)
    with TemporaryDirectory(dir=output) as directory:
        temporary = Path(directory)
        timings = {'edge': 0.0, 'local': 0.0, 'backoff': 0.0}
        with log_tts_timing(f'section {section}, local pause assets', timings, 'local'):
            pauses = load_pauses(pause_cache, temporary)
        pcm = bytearray()
        subtitles = edge_tts.SubMaker()
        inserted_at = []
        for index, (text, pause) in enumerate(plan, 1):
            segment_path = checkpoint / f'{index:04d}.zip' if checkpoint is not None else None
            cached = None
            if segment_path is not None:
                with log_tts_timing(f'section {section}, segment {index}, checkpoint lookup', timings, 'local'):
                    cached = load_segment_checkpoint(segment_path, text)
            if cached is not None:
                speech, cues = cached
                print(f'Reusing cached segment {index}/{len(plan)} for section {section}', flush=True)
            else:
                print(f'Synthesizing section {section}, segment {index}/{len(plan)}', flush=True)
                segment = temporary / 'speech.mp3'
                if first_audio_wait is not None:
                    first_audio_wait['segments'] += 1
                for attempt in range(3):
                    try:
                        label = f'section {section}, segment {index}/{len(plan)}, script attempt {attempt + 1}/3'
                        stream_timing = {}
                        with log_tts_timing(f'{label}, {len(text)} chars, Edge TTS wait', timings, 'edge',
                                            report=True, stream_timing=stream_timing, first_audio_wait=first_audio_wait):
                            cues = text_to_mp3(text, segment, None, use_voice, TTS_RATE, TTS_VOLUME,
                                               stream_timing=stream_timing).cues
                        with log_tts_timing(f'{label}, local decode', timings, 'local'):
                            speech = decode_pcm(segment)
                            if not speech:
                                raise no_audio('Decoded segment contains no audio')
                        print(f'TTS audio: {label}, duration {len(speech) / (2 * SAMPLE_RATE):.2f}s', flush=True)
                        break
                    except retryable as error:
                        if attempt == 2:
                            print(f'TTS timing summary (failed): section {section}, '
                                  f'Edge TTS wait {timings["edge"]:.2f}s, local audio {timings["local"]:.2f}s, '
                                  f'script retry waits {timings["backoff"]:.2f}s', flush=True)
                            raise RuntimeError(f'Edge TTS failed for section {section}, segment {index}: {error}') from error
                        with log_tts_timing(f'{label}, script retry wait ({2 ** attempt}s scheduled)',
                                            timings, 'backoff', report=True):
                            time.sleep(2 ** attempt)
                if segment_path is not None:
                    with log_tts_timing(f'section {section}, segment {index}, checkpoint', timings, 'local'):
                        save_segment_checkpoint(segment_path, speech, cues, text)
            with log_tts_timing(f'section {section}, segment {index}, local assembly', timings, 'local'):
                trimmed = 0
                if not keep_edge_silence:
                    speech, trimmed = trim_edge_silence(speech)
                start = timedelta(seconds=(len(pcm) // 2) / SAMPLE_RATE)
                offset = start - timedelta(seconds=trimmed / SAMPLE_RATE)
                end = start + timedelta(seconds=(len(speech) // 2) / SAMPLE_RATE)
                for cue in cues:
                    cue_start = max(start, cue.start + offset)
                    cue_end = min(cue.end + offset, end)
                    if cue_start < cue_end:
                        subtitles.feed({
                            'type': 'SentenceBoundary',
                            'offset': round(cue_start / timedelta(microseconds=1)) * 10,
                            'duration': round((cue_end - cue_start) / timedelta(microseconds=1)) * 10,
                            'text': cue.content,
                        })
                pcm.extend(speech)
                inserted_at.append((len(pcm) // 2) * 1000 / SAMPLE_RATE)
                pcm.extend(pauses[pause])

        with log_tts_timing(f'section {section}, local encode, check and save', timings, 'local', report=True):
            staged_mp3 = temporary / f'{name}.mp3'
            staged_txt = temporary / f'{name}.txt'
            staged_srt = temporary / f'{name}.srt'
            staged_lrc = temporary / f'{name}.lrc'
            ffmpeg('-f', 's16le', '-ar', str(SAMPLE_RATE), '-ac', '1', '-i', 'pipe:0',
                   '-c:a', 'libmp3lame', staged_mp3, pcm=pcm)
            save_text(staged_txt, plan_text)
            save_text(staged_srt, subtitles.get_srt())
            srt_to_lrc.srt_to_lrc(staged_srt, staged_lrc)
            checks = [staged_txt, staged_srt]
            if keep_edge_silence:
                from check_lla_tts import audit_v1

                report = audit_v1(staged_mp3, plan=plan, inserted_at=inserted_at, expected_samples=len(pcm) // 2)
                checks.append(report)
            delivery = output if delivery_dir is None else delivery_dir
            delivery.mkdir(parents=True, exist_ok=True)
            mp3 = delivery / staged_mp3.name
            releases = [(path, output / path.name) for path in checks]
            releases.extend([(staged_lrc, delivery / staged_lrc.name), (staged_mp3, mp3)])
            publish_section_outputs(releases, output / f'.{name}.lock')
            if checkpoint is not None and checkpoint.exists():
                try:
                    rmtree(checkpoint)
                    if not any(checkpoint.parent.iterdir()):
                        checkpoint.parent.rmdir()
                except OSError as error:
                    # Published outputs are valid even if checkpoint cleanup fails.
                    print(f'TTS checkpoint cleanup: {error}', flush=True)
        print(f'TTS timing summary: section {section}, '
              f'Edge TTS wait {timings["edge"]:.2f}s, local audio {timings["local"]:.2f}s, '
              f'script retry waits {timings["backoff"]:.2f}s', flush=True)
        return mp3


def synthesize_azure_section(source, section, output, delivery, *, first_audio_wait=None):
    """One Azure SSML request per section; no local pause or segment assembly."""
    from azure_tts_backend import plan_to_mp3
    from edge_tts import SubMaker

    title, plan = plan_section(source, section, skip_empty=True, pause_after=AZURE_PAUSE_AFTER)
    if not plan:
        return None
    filename_title = re.sub(r' */ *', ' ', title)
    if not filename_title.strip() or re.search(r'[<>:"\\|?*\x00-\x1f]', filename_title):
        raise ValueError(f'Section {section} title cannot be used as a filename: {title!r}')
    name = f'{section:04d}-{filename_title}'
    output.mkdir(parents=True, exist_ok=True)
    delivery.mkdir(parents=True, exist_ok=True)
    full_text = ' '.join(text for text, _ in plan)
    timings = {'edge': 0.0, 'local': 0.0, 'backoff': 0.0}
    stream_timing = {}
    with TemporaryDirectory(dir=output) as directory:
        temporary = Path(directory)
        raw = temporary / 'speech.mp3'
        print(f'Synthesizing section {section}, Azure single request ({len(plan)} planned segments)', flush=True)
        if first_audio_wait is not None:
            first_audio_wait['segments'] += 1
        with log_tts_timing(f'section {section}, {len(full_text)} chars, Azure TTS wait',
                            timings, 'edge', report=True, stream_timing=stream_timing,
                            first_audio_wait=first_audio_wait):
            result = plan_to_mp3(plan, raw, None, use_voice, TTS_RATE, TTS_VOLUME,
                                 stream_timing=stream_timing)
        with log_tts_timing(f'section {section}, local encode, check and save', timings, 'local', report=True):
            speech = decode_pcm(raw)
            cues = result.cues
            try:
                validate_segment(speech, cues, full_text)
            except ValueError:
                # A service sentence boundary can omit part of the SSML text.
                # Word boundaries are safe only if they cover all spoken text.
                cues = result.word_cues
                validate_segment(speech, cues, full_text)
            duration = timedelta(seconds=len(speech) / (2 * SAMPLE_RATE))
            subtitles = SubMaker()
            previous = timedelta(0)
            for cue in cues:
                start, end = max(timedelta(0), cue.start), min(duration, cue.end)
                if start >= end or start < previous:
                    raise ValueError('Azure subtitle timestamps are invalid')
                previous = start
                subtitles.feed({'type': 'SentenceBoundary',
                                'offset': round(start / timedelta(microseconds=1)) * 10,
                                'duration': round((end - start) / timedelta(microseconds=1)) * 10,
                                'text': cue.content})
            staged_mp3 = temporary / f'{name}.mp3'
            staged_txt = temporary / f'{name}.txt'
            staged_srt = temporary / f'{name}.srt'
            staged_lrc = temporary / f'{name}.lrc'
            staged_report = temporary / f'{name}.azure.json'
            ffmpeg('-f', 's16le', '-ar', str(SAMPLE_RATE), '-ac', '1', '-i', 'pipe:0',
                   '-c:a', 'libmp3lame', staged_mp3, pcm=speech)
            if len(decode_pcm(staged_mp3)) != len(speech):
                raise ValueError('Azure final audio duration differs after encoding')
            save_text(staged_txt, '\n\n'.join(
                f'[Segment {index}, {pause} ms after]\n{text}'
                for index, (text, pause) in enumerate(plan, 1)) + '\n')
            save_text(staged_srt, subtitles.get_srt())
            srt_to_lrc.srt_to_lrc(staged_srt, staged_lrc)
            save_text(staged_report, json.dumps({
                'provider': 'azure', 'requests': 1, 'planned_break_ms': [p for _, p in plan],
                'audio_duration_ms': round(duration.total_seconds() * 1000), 'subtitle_cues': len(cues),
                'subtitle_coverage': 'complete',
            }, indent=2) + '\n')
            if not staged_lrc.stat().st_size:
                raise ValueError('Azure LRC is empty')
            mp3 = delivery / staged_mp3.name
            releases = [(path, output / path.name) for path in (staged_txt, staged_srt, staged_report)]
            releases.extend([(staged_lrc, delivery / staged_lrc.name), (staged_mp3, mp3)])
            publish_section_outputs(releases, output / f'.{name}.lock')
        print(f'TTS timing summary: section {section}, Azure TTS wait {timings["edge"]:.2f}s, '
              f'local audio {timings["local"]:.2f}s, requests 1', flush=True)
        return mp3


def generate_v1_section(source, section, build_dir, range_label=None, *, first_audio_wait=None, provider="edge"):
    if source.name not in V1_INPUT_NAMES:
        raise ValueError(f'Expected one of: {", ".join(V1_INPUT_NAMES)}')
    if not source.is_file():
        raise ValueError(f'LLA input file does not exist: {source}')
    if section < 1:
        raise ValueError('Section must be a positive line number')
    if provider == 'azure':
        build_dir = build_dir.with_name(build_dir.name + '-azure')
        output = build_dir / 'segmented-mp3' / source.stem
        delivery = build_dir / 'TTS' / source.stem
        if range_label is not None:
            delivery = delivery / range_label
        mp3 = synthesize_azure_section(source, section, output, delivery, first_audio_wait=first_audio_wait)
        if mp3 is not None:
            print(f'MP3: {mp3}')
            print(f'LRC: {mp3.with_suffix(".lrc")}')
        return mp3
    if provider != 'edge':
        raise ValueError(f'Unknown TTS provider: {provider}')
    output = build_dir / 'segmented-mp3' / source.stem
    delivery_dir = build_dir / 'TTS' / source.stem
    if range_label is not None:
        delivery_dir = delivery_dir / range_label
    mp3 = synthesize_section(source, section, output, build_dir / 'pause-mp3', keep_edge_silence=True,
                             delivery_dir=delivery_dir,
                             skip_empty=True, name_from_title=True, first_audio_wait=first_audio_wait,
                             checkpoint_root=build_dir / 'segment-checkpoints' / source.stem)
    if mp3 is None:
        print(f'Section {section} has no PHRASE entries in {source.name}. Skipped.')
        return
    print(f'MP3: {mp3}')
    print(f'LRC: {mp3.with_suffix(".lrc")}')
    print(f'Checks: {output / (mp3.stem + ".pauses.json")}')


def do_the_job():
    # 创建文件夹（已存在不会报错）
    mp3_folder = "build/LLA/mp3"
    txt_folder = "build/LLA/txt"
    if not dry_run:
        os.makedirs(mp3_folder, exist_ok=True)
        os.makedirs(txt_folder, exist_ok=True)
    dry_run_texts = []
    
    for i in range(file_num):
        print(f"\n")
        start = start_topic_id + i * topics_per_file
        end = start + topics_per_file - 1
        if end >= max_topic_id:
            end = max_topic_id

        raw_text, tts_text = read_n_lines_from_lla(
            input_txt,
            start_line=start,
            n=topics_per_file,
        )

        if not raw_text:
            print(f"No text for topics {start}-{end}, stop.")
            break

        if dry_run:
            dry_run_texts.append(tts_text)
            continue

        base = f"{start}-{end}"
        # 文件路径
        #raw_txt_path = os.path.join(txt_folder, f"{base}_lla.txt")
        tts_txt_path = os.path.join(txt_folder, f"{base}_tts.txt")
        srt_path     = os.path.join(txt_folder, f"{base}.srt")
        lrc_path     = os.path.join(mp3_folder, f"{base}.lrc")
        mp3_path     = os.path.join(mp3_folder, f"{base}.mp3")

        # 保存
        #save_text(raw_txt_path, raw_text)
        save_text(tts_txt_path, tts_text)
        #print(f"Raw text saved to: {raw_txt_path}")
        print(f"TTS text saved to: {tts_txt_path}")

        print(f"=== Generating {mp3_path} ===")
        #asyncio.run(
        text_to_mp3(
            text=tts_text,
            output_mp3=mp3_path,
            output_srt=srt_path,
            voice=use_voice,
            rate="-20%", # rate: str = "+0%",
            volume="+0%",
        )
        #)
        srt_to_lrc.srt_to_lrc(srt_path, lrc_path)

        print(f"MP3 saved to: {mp3_path}")

    if dry_run:
        os.makedirs("build/LLA", exist_ok=True)
        path = "build/LLA/generated_tts_merged.txt"
        save_text(path, "\n".join(dry_run_texts))
        print(f"TTS text saved to: {path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--section', type=int, help='Synthesize a single 1-based LLA section with pauses')
    parser.add_argument('--input', type=Path, default=Path(input_txt))
    parser.add_argument('--plan-only', action='store_true', help='Write the section plan without synthesis')
    parser.add_argument('--keep-edge-silence', action='store_true',
                        help='Keep Edge segment edges and write a separate -uncut file')
    args = parser.parse_args()
    start_time = time.time()
    if args.section is None:
        if args.plan_only:
            parser.error('--plan-only requires --section')
        if args.keep_edge_silence:
            parser.error('--keep-edge-silence requires --section')
        input_txt = args.input
        do_the_job()
    else:
        if args.section < 1:
            parser.error('--section must be positive')
        synthesize_section(args.input, args.section, Path('build/LLA/segmented-mp3'),
                           Path('build/LLA/pause-mp3'), plan_only=args.plan_only,
                           keep_edge_silence=args.keep_edge_silence,
                           delivery_dir=Path('build/LLA/TTS') if args.keep_edge_silence else None)
    assert debug_replacement_cnt == 0, f"debug_replacement_cnt = {debug_replacement_cnt}"
    print("Done, takes %.2f s" % (time.time() - start_time))
