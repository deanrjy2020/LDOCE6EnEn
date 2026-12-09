"""Check the finished V1 LLA audio, its pauses, and its subtitle files."""

import argparse
from array import array
from itertools import groupby
import json
from math import log10
from pathlib import Path
import re
from statistics import median
import subprocess
import sys


SAMPLE_RATE = 24000
SAMPLES_PER_MS = SAMPLE_RATE // 1000
QUIET_PEAK = 130  # Approximately -48 dBFS for signed 16-bit PCM.
ENCODER_TOLERANCE_MS = 30
CAPTION_TOLERANCE_MS = 350
LONG_PAUSE_EXTRA_MS = 1500
LEVEL_WINDOW_SAMPLES = 20 * SAMPLES_PER_MS
PCM_FULL_SCALE = 32768
QUIET_VOICE_DBFS = -32
LOUD_VOICE_DBFS = -12
LEVEL_JUMP_DB = 6


def read_plan(path):
    parts = re.split(r'(?m)^\[Segment (\d+), (\d+) ms after\]\n',
                     path.read_text(encoding='utf-8'))
    if parts[0] or not parts[1:] or list(map(int, parts[1::3])) != list(range(1, len(parts[1::3]) + 1)):
        raise ValueError(f'Invalid segment plan: {path}')
    return [(text.strip(), int(ms)) for ms, text in zip(parts[2::3], parts[3::3], strict=True)]


def time_ms(timestamp):
    *minutes, seconds, ms = map(int, re.split(r'[:.,]', timestamp))
    total = 0
    for part in minutes:
        total = total * 60 + part
    return (total * 60 + seconds) * 1000 + ms


def read_lrc(path):
    lines = path.read_text(encoding='utf-8').splitlines()
    cues = []
    for index, line in enumerate(lines, 1):
        match = re.fullmatch(r'\[(\d+:\d{2}\.\d{3})\](.+)', line)
        if not match:
            raise ValueError(f'Invalid LRC cue {index}: {path}')
        start = time_ms(match[1])
        if cues and start < cues[-1][0]:
            raise ValueError(f'LRC cue {index} is out of order: {path}')
        cues.append((start, ' '.join(match[2].split())))
    if not cues:
        raise ValueError(f'Empty LRC file: {path}')
    return cues


def read_subtitles(srt_path, lrc_path, duration_ms):
    cues = []
    previous_start = -1
    stamp = r'\d{2,}:\d{2}:\d{2},\d{3}'
    for index, block in enumerate(srt_path.read_text(encoding='utf-8').strip().split('\n\n'), 1):
        match = re.fullmatch(rf'{index}\n({stamp}) --> ({stamp})\n(.+)', block, re.S)
        if not match:
            raise ValueError(f'Invalid SRT cue {index}: {srt_path}')
        start, end = map(time_ms, match.groups()[:2])
        if not (0 <= start < end <= duration_ms + 1 and start >= previous_start):
            raise ValueError(f'SRT cue {index} has invalid timing: {srt_path}')
        cues.append((start, end, ' '.join(match[3].split())))
        previous_start = start

    lyrics = read_lrc(lrc_path)
    if len(lyrics) != len(cues):
        raise ValueError(f'LRC and SRT have different cue counts: {lrc_path}')
    for index, (lyric, (start, _, text)) in enumerate(zip(lyrics, cues, strict=True), 1):
        if lyric != (start, text):
            raise ValueError(f'LRC cue {index} differs from SRT: {lrc_path}')
    return cues


def group_cues(plan, cues):
    def normalize(text):
        return re.sub(r'\W+', '', text.casefold())

    cursor = 0
    groups = []
    for segment, (text, _) in enumerate(plan, 1):
        expected = normalize(text)
        start = cursor
        while cursor < len(cues) and expected:
            phrase = normalize(cues[cursor][2])
            if not expected.startswith(phrase):
                break
            expected = expected[len(phrase):]
            cursor += 1
        if expected or cursor == start:
            raise ValueError(f'Subtitle text does not cover segment {segment}')
        groups.append(cues[start:cursor])
    if cursor != len(cues):
        raise ValueError('Subtitles contain unexpected text after the last segment')
    return groups


def quiet_intervals(samples):
    start = 0
    for quiet, run in groupby(samples, key=lambda sample: abs(sample) <= QUIET_PEAK):
        end = start + sum(1 for _ in run)
        if quiet and end - start >= 100 * SAMPLES_PER_MS:
            yield start / SAMPLES_PER_MS, end / SAMPLES_PER_MS
        start = end


def check_cue_audio(samples, cues):
    for index, (start, end, _) in enumerate(cues, 1):
        window = samples[start * SAMPLES_PER_MS:end * SAMPLES_PER_MS]
        if not any(abs(sample) > QUIET_PEAK for sample in window):
            raise ValueError(f'Subtitle cue {index} falls entirely in silence')


def measure_pauses(samples, plan, groups, inserted_at):
    duration = len(samples) / SAMPLES_PER_MS
    gaps = list(quiet_intervals(samples))
    pauses = []
    previous_end = 0
    for index, (_, expected) in enumerate(plan):
        final = index + 1 == len(plan)
        last_cue_start = groups[index][-1][0]
        if inserted_at is not None:
            insert_start = inserted_at[index]
            insert_end = insert_start + expected
            candidates = [(start, end) for start, end in gaps
                          if start <= insert_start + ENCODER_TOLERANCE_MS
                          and end >= insert_end - ENCODER_TOLERANCE_MS
                          and min(end, insert_end) - max(start, insert_start) >= expected - ENCODER_TOLERANCE_MS]
        else:
            next_start = duration if final else groups[index + 1][0][0]
            tolerance = ENCODER_TOLERANCE_MS if final else CAPTION_TOLERANCE_MS
            candidates = [(start, end) for start, end in gaps
                          if start >= last_cue_start and abs(end - next_start) <= tolerance]
        if len(candidates) != 1:
            raise ValueError(f'Segment {index + 1}: expected one quiet interval, found {len(candidates)}')
        start, end = candidates[0]
        if end - start < expected - ENCODER_TOLERANCE_MS:
            raise ValueError(f'Segment {index + 1}: pause {end - start:.0f} ms is shorter than {expected} ms')
        for cue_start, cue_end, _ in groups[index]:
            if cue_end <= previous_end or cue_start >= start:
                raise ValueError(f'Segment {index + 1}: subtitle falls outside the speech between pauses')
        speech = samples[round(previous_end * SAMPLES_PER_MS):round(start * SAMPLES_PER_MS)]
        if not any(abs(sample) > QUIET_PEAK for sample in speech):
            raise ValueError(f'Segment {index + 1}: no audible signal before the pause')
        pauses.append({'segment': index + 1, 'planned_ms': expected, 'measured_ms': round(end - start, 3),
                       'quiet_start_ms': round(start, 3), 'quiet_end_ms': round(end, 3)})
        previous_end = end
    return pauses


def measure_audio_levels(samples, pauses):
    levels = []
    speech_start_ms = 0
    for pause in pauses:
        start = round(speech_start_ms * SAMPLES_PER_MS)
        end = round(pause['quiet_start_ms'] * SAMPLES_PER_MS)
        speech = samples[start:end]
        active_energy = 0
        active_samples = 0
        for index in range(0, len(speech), LEVEL_WINDOW_SAMPLES):
            window = speech[index:index + LEVEL_WINDOW_SAMPLES]
            energy = sum(sample * sample for sample in window)
            if energy > QUIET_PEAK ** 2 * len(window):
                active_energy += energy
                active_samples += len(window)
        rms = round(10 * log10(active_energy / (active_samples * PCM_FULL_SCALE ** 2)), 2) if active_samples else None
        peak = max(max(speech), -min(speech))
        levels.append({'segment': pause['segment'], 'start_ms': speech_start_ms, 'active_rms_dbfs': rms,
                       'sample_peak_dbfs': round(20 * log10(peak / PCM_FULL_SCALE), 2),
                       'clipped_samples': speech.count(PCM_FULL_SCALE - 1) + speech.count(-PCM_FULL_SCALE)})
        speech_start_ms = pause['quiet_end_ms']

    audible = [level['active_rms_dbfs'] for level in levels if level['active_rms_dbfs'] is not None]
    typical = median(audible) if audible else None
    warnings = []
    for level in levels:
        rms = level['active_rms_dbfs']
        issues = []
        if rms is None:
            issues.append('no sustained audible signal')
        elif rms < max(QUIET_VOICE_DBFS, typical - LEVEL_JUMP_DB):
            issues.append(f'quiet speech ({rms:.2f} dBFS)')
        elif rms > min(LOUD_VOICE_DBFS, typical + LEVEL_JUMP_DB):
            issues.append(f'loud speech ({rms:.2f} dBFS)')
        if level['clipped_samples']:
            issues.append(f'{level["clipped_samples"]} samples at the PCM limits')
        if issues:
            warnings.append({**level, 'issues': issues})
    return levels, warnings


def playback_time(ms):
    minutes, remainder = divmod(round(ms), 60000)
    seconds, milliseconds = divmod(remainder, 1000)
    return f'{minutes:02d}:{seconds:02d}.{milliseconds:03d}'


def audit_v1(mp3, *, plan=None, inserted_at=None, expected_samples=None, sidecars=None):
    checks = mp3 if sidecars is None else sidecars / mp3.name
    path = checks.with_suffix('.pauses.json')
    if plan is None:
        plan = read_plan(checks.with_suffix('.txt'))
    if expected_samples is None and path.is_file():
        expected_samples = json.loads(path.read_text(encoding='utf-8')).get('expected_sample_count')
    pcm = subprocess.check_output([
        'ffmpeg', '-nostdin', '-hide_banner', '-loglevel', 'error', '-xerror', '-err_detect', 'explode', '-i', str(mp3),
        '-f', 's16le', '-ar', str(SAMPLE_RATE), '-ac', '1', 'pipe:1',
    ])
    samples = array('h', pcm)
    if not samples:
        raise ValueError(f'MP3 has no decodable audio: {mp3}')
    if expected_samples is not None and len(samples) != expected_samples:
        raise ValueError(f'MP3 duration mismatch: assembled {expected_samples} samples, decoded {len(samples)}')
    duration = len(samples) / SAMPLES_PER_MS
    cues = read_subtitles(checks.with_suffix('.srt'), mp3.with_suffix('.lrc'), duration)
    groups = group_cues(plan, cues)
    check_cue_audio(samples, cues)
    pauses = measure_pauses(samples, plan, groups, inserted_at)
    levels, level_warnings = measure_audio_levels(samples, pauses)
    summary = []
    for expected in sorted({pause['planned_ms'] for pause in pauses}):
        measured = [pause['measured_ms'] for pause in pauses if pause['planned_ms'] == expected]
        summary.append({'planned_ms': expected, 'count': len(measured), 'min_ms': min(measured),
                        'median_ms': round(median(measured), 3), 'max_ms': max(measured)})
    long_pauses = [pause for pause in pauses if pause['measured_ms'] > pause['planned_ms'] + LONG_PAUSE_EXTRA_MS]
    report = {'version': 'v1', 'pause_positions': 'assembly' if inserted_at is not None else 'subtitles',
              'duration_ms': round(duration, 3), 'subtitle_cues': len(cues), 'summary': summary, 'pauses': pauses,
              'long_pause_extra_ms': LONG_PAUSE_EXTRA_MS, 'long_pause_warnings': long_pauses,
              'expected_sample_count': expected_samples, 'decoded_sample_count': len(samples),
              'segment_levels': levels, 'level_warnings': level_warnings}
    path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8', newline='\n')
    for pause in long_pauses:
        print(f'Warning: {mp3.stem} segment {pause["segment"]} at {playback_time(pause["quiet_start_ms"])}: '
              f'pause measured {pause["measured_ms"]:.3f} ms, planned {pause["planned_ms"]} ms plus Edge silence.',
              file=sys.stderr)
    for warning in level_warnings:
        print(f'Warning: {mp3.stem} segment {warning["segment"]} at {playback_time(warning["start_ms"])}: '
              f'{", ".join(warning["issues"])}.', file=sys.stderr)
    return path


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mp3', type=Path, nargs='+', help='V1 MP3s with matching LRC files beside them')
    parser.add_argument('--sidecars-dir', type=Path, help='Directory containing the check TXT and SRT files')
    args = parser.parse_args()
    for path in args.mp3:
        print(audit_v1(path, sidecars=args.sidecars_dir))
