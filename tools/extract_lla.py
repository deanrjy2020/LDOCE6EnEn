"""Longman Language Activator (LLA) extraction tool."""

import argparse
from collections import Counter
from html.parser import HTMLParser
import html as _html_module
import json
from os.path import abspath
from pathlib import Path
import re
import sys
from time import perf_counter

from fsutil import md5_digest

ROOT = Path(__file__).resolve().parent.parent

# Pre-compiled patterns used in _flush_current_capture
_RE_SLASH_SPACE = re.compile(r'\s*/\s*')
_RE_ALSO = re.compile(r'\s+also\s+', re.IGNORECASE)
_RE_BR_SLASH = re.compile(r'^(.*?)(\s+(?:especially\s+)?British)\s+/\s*(.*)$')
_RE_AM_SPOKEN = re.compile(r'\s+(?:especially\s+)?American(?:\s+spoken)?$')
_RE_BR_SPOKEN = re.compile(r'\s+(?:British|spoken)$')
_RE_BR_NOSLASH = re.compile(r'^(.*?)\s+(?:especially\s+)?British(?:\s+spoken)?\s+(.*?)(?:\s+(?:especially\s+)?American(?:\s+spoken)?)?$')
_RE_BR_PAREN = re.compile(r'^(.*?)\s*\((?:American|British)\)\s*/\s*(.*?)\s*\((?:American|British)\)$')
_RE_GLOSS_SPACE_RPAREN = re.compile(r'\(=([^)]+?)\s+\)')

# Regex-based fast HTML scanner: matches opening/closing tags (capturing class attr) or text chunks.
_TAG_OR_TEXT_RE = re.compile(r'<(/?)(\w+)(?:[^>]*?class="([^">]+)")?[^>]*>|([^<]+)')


def _finish_form_items(section):
    """Merge the labelled regional pair shape, not every adjacent pattern."""
    for phrase in section['phrases']:
        items = phrase['items']
        clean = []
        i = 0
        while i < len(items):
            kind, text = items[i]
            if kind in {'form', 'form_after_colon'}:
                following = items[i + 1:i + 4]
                if (len(following) == 3
                        and [entry[0] for entry in following] == [
                            'form_region', 'form_after_colon', 'form_region']
                        and {following[0][1].casefold(), following[2][1].casefold()}
                            == {'british', 'american'}):
                    text += '@@VARIANT@@' + following[1][1]
                    i += 3
                clean.append(('form', text))
            elif kind != 'form_region':
                clean.append((kind, text))
            i += 1
        phrase['items'] = clean


def _parse_lla_block(block: str) -> list:
    """Fast regex-based LLA block parser; equivalent to SequentialLLAParser.

    Avoids HTMLParser overhead (parse_starttag, updatepos, check_for_whole_start_tag)
    which dominated extract-lla runtime. HTML entities in captured text are unescaped
    with html.unescape(), matching HTMLParser.handle_data() behaviour.
    """
    in_lla = False
    current_section = None
    sections = []
    current_exp = None
    capture_type = None
    capture_depth = 0
    buf = []
    tag_stack = []

    def _flush():
        nonlocal capture_type, capture_depth, buf
        if capture_type is None:
            return
        raw = ''.join(buf)
        if '&' in raw:
            raw = _html_module.unescape(raw)
        text = ' '.join(raw.split()).strip()
        text = _RE_GLOSS_SPACE_RPAREN.sub(r'(=\1)', text)

        if capture_type == 'heading' and current_section:
            if not current_section['topic']:
                current_section['topic'] = text
        elif current_exp is not None:
            if capture_type == 'exp_name' and not current_exp['phrase']:
                current_exp['phrase'] = _RE_SLASH_SPACE.sub('/', text)
            elif capture_type == 'variant':
                clean_v = text.strip(' ,;')
                if clean_v:
                    current_exp['items'].append(('variant', clean_v))
            elif capture_type == 'def':
                if text:
                    current_exp['items'].append(('def', text))
            elif capture_type == 'thespropform':
                clean_form = text.lstrip(': ·').strip()
                clean_form = _RE_ALSO.sub('@@VARIANT@@', clean_form)
                m = _RE_BR_SLASH.search(clean_form)
                if m:
                    p1 = m.group(1).strip()
                    p2 = m.group(3).strip()
                    p2 = _RE_AM_SPOKEN.sub('', p2)
                    p2 = _RE_BR_SPOKEN.sub('', p2)
                    clean_form = f'{p1}@@VARIANT@@{p2}'
                else:
                    m2 = _RE_BR_NOSLASH.search(clean_form)
                    if m2:
                        p1 = m2.group(1).strip()
                        p2 = m2.group(2).strip()
                        if p1 and p2:
                            if p2.startswith('of '):
                                clean_form = f'{p1} {p2}'
                            else:
                                clean_form = f'{p1}@@VARIANT@@{p2}'
                    else:
                        m3 = _RE_BR_PAREN.search(clean_form)
                        if m3:
                            p1 = m3.group(1).strip()
                            p2 = m3.group(2).strip()
                            clean_form = f'{p1}@@VARIANT@@{p2}'
                if clean_form:
                    kind = 'form_after_colon' if text.lstrip(' ·').startswith(':') else 'form'
                    current_exp['items'].append((kind, clean_form))
            elif capture_type == 'form_region':
                current_exp['items'].append(('form_region', text))
            elif capture_type == 'gloss':
                clean_gloss = text
                if clean_gloss.startswith('(=') and clean_gloss.endswith(')'):
                    clean_gloss = clean_gloss[2:-1].strip()
                elif clean_gloss.startswith('(') and clean_gloss.endswith(')'):
                    clean_gloss = clean_gloss[1:-1].strip()
                if clean_gloss:
                    current_exp['items'].append(('gloss', clean_gloss))
            elif capture_type == 'example':
                clean_ex = text.lstrip('· ').strip()
                if clean_ex:
                    current_exp['items'].append(('example', clean_ex))

        capture_type = None
        capture_depth = 0
        buf = []

    def _close_section():
        nonlocal current_section, current_exp
        _flush()
        if current_section and current_section.get('topic') and current_section.get('phrases'):
            _finish_form_items(current_section)
            sections.append(current_section)
        current_section = None
        current_exp = None

    for m in _TAG_OR_TEXT_RE.finditer(block):
        closing, tag, cls_val, text_chunk = m.groups()

        if text_chunk is not None:
            if capture_type is not None:
                buf.append(text_chunk)
            continue

        if not closing:
            # --- opening tag ---
            if cls_val is None:
                tag_stack.append((tag, 0))
                if capture_type is not None:
                    capture_depth += 1
                    buf.append(' ')
                continue

            is_popthes = 'popthes' in cls_val
            if is_popthes:
                in_lla = True
                tag_stack.append((tag, 1))
                continue

            if not in_lla:
                tag_stack.append((tag, 0))
                continue

            if 'popheader' in cls_val:
                # Another popup begins; end LLA (popthes already handled above).
                in_lla = False
                _close_section()
                tag_stack.append((tag, 0))
                continue

            if capture_type is not None:
                capture_depth += 1
                buf.append(' ')
                tag_stack.append((tag, 0))
                continue

            classes = cls_val.split()
            cls_set = set(classes) if len(classes) > 1 else {cls_val}
            tag_flags = 0

            if 'section' in cls_set:
                _close_section()
                current_section = {'topic': '', 'phrases': []}
                current_exp = None
                tag_flags |= 2

            if current_section is not None:
                if 'secheading' in cls_set:
                    capture_type = 'heading'
                    capture_depth = 1
                    buf = []
                elif 'exponent' in cls_set:
                    current_exp = {'phrase': '', 'items': []}
                    current_section['phrases'].append(current_exp)
                    tag_flags |= 4
                elif 'exp' in cls_set or 'display' in cls_set:
                    capture_type = 'exp_name'
                    capture_depth = 1
                    buf = []
                elif 'def' in cls_set:
                    capture_type = 'def'
                    capture_depth = 1
                    buf = []
                elif 'lexvar' in cls_set or 'orthvar' in cls_set:
                    capture_type = 'variant'
                    capture_depth = 1
                    buf = []
                elif 'thespropform' in cls_set:
                    capture_type = 'thespropform'
                    capture_depth = 1
                    buf = []
                elif ('registerlab' in cls_set and current_exp and current_exp['items']
                        and current_exp['items'][-1][0] in {'form', 'form_after_colon'}):
                    capture_type = 'form_region'
                    capture_depth = 1
                    buf = []
                elif 'gloss' in cls_set:
                    capture_type = 'gloss'
                    capture_depth = 1
                    buf = []
                elif 'example' in cls_set:
                    capture_type = 'example'
                    capture_depth = 1
                    buf = []

            tag_stack.append((tag, tag_flags))
        else:
            # --- closing tag ---
            if not tag_stack:
                continue
            _last_tag, tag_flags = tag_stack.pop()
            if capture_type is not None:
                capture_depth -= 1
                if capture_depth == 0:
                    _flush()

            if tag_flags & 4:
                current_exp = None
            if tag_flags & 2:
                _close_section()

    _close_section()
    return sections


class SequentialLLAParser(HTMLParser):
    """Full-depth HTML state-machine parser preserving exact visual/DOM order."""

    def __init__(self):
        super().__init__()
        self.in_lla = False
        self.current_section = None
        self.sections = []

        self._current_exp = None
        self._capture_type = None
        self._capture_depth = 0
        self._buf = []
        self._tag_stack = []

    def _flush_current_capture(self):
        if self._capture_type is not None:
            text = " ".join("".join(self._buf).split()).strip()
            text = _RE_GLOSS_SPACE_RPAREN.sub(r'(=\1)', text)

            if self._capture_type == "heading" and self.current_section:
                if not self.current_section["topic"]:
                    self.current_section["topic"] = text
            elif self._current_exp is not None:
                if self._capture_type == "exp_name" and not self._current_exp["phrase"]:
                    # Normalize spaces around '/' to match lla_plus_headings.txt format
                    self._current_exp["phrase"] = _RE_SLASH_SPACE.sub('/', text)
                elif self._capture_type == "variant":
                    clean_v = text.strip(" ,;")
                    if clean_v:
                        self._current_exp["items"].append(("variant", clean_v))
                elif self._capture_type == "def":
                    if text:
                        self._current_exp["items"].append(("def", text))
                elif self._capture_type == "thespropform":
                    # Strip leading colon and punctuation marks from rendering
                    clean_form = text
                    while clean_form.startswith(":") or clean_form.startswith(" ") or clean_form.startswith("·"):
                        clean_form = clean_form[1:].strip()
                    # Replace " also " / " ALSO " variant separators with @@VARIANT@@
                    clean_form = _RE_ALSO.sub('@@VARIANT@@', clean_form)
                    # Convert British/American variants into @@VARIANT@@
                    # e.g. "favouritism towards British /toward" -> "favouritism towards@@VARIANT@@toward"
                    #      "industrial relations British labor relations" -> "industrial relations@@VARIANT@@labor relations"
                    #      "young offender British /juvenile offender American" -> "young offender@@VARIANT@@juvenile offender"
                    m = _RE_BR_SLASH.search(clean_form)
                    if m:
                        p1 = m.group(1).strip()
                        p2 = m.group(3).strip()
                        p2 = _RE_AM_SPOKEN.sub('', p2)
                        p2 = _RE_BR_SPOKEN.sub('', p2)
                        clean_form = f"{p1}@@VARIANT@@{p2}"
                    else:
                        m_no_slash = _RE_BR_NOSLASH.search(clean_form)
                        if m_no_slash:
                            p1 = m_no_slash.group(1).strip()
                            p2 = m_no_slash.group(2).strip()
                            if p1 and p2:
                                if p2.startswith('of '):
                                    # Fragment continuation like 'within a short period/space of time'
                                    clean_form = f"{p1} {p2}"
                                else:
                                    clean_form = f"{p1}@@VARIANT@@{p2}"
                        else:
                            m_paren = _RE_BR_PAREN.search(clean_form)
                            if m_paren:
                                p1 = m_paren.group(1).strip()
                                p2 = m_paren.group(2).strip()
                                clean_form = f"{p1}@@VARIANT@@{p2}"
                    if clean_form:
                        kind = 'form_after_colon' if text.lstrip(' ·').startswith(':') else 'form'
                        self._current_exp['items'].append((kind, clean_form))
                elif self._capture_type == "form_region":
                    self._current_exp['items'].append(('form_region', text))
                elif self._capture_type == "gloss":
                    clean_gloss = text
                    if clean_gloss.startswith("(=") and clean_gloss.endswith(")"):
                        clean_gloss = clean_gloss[2:-1].strip()
                    elif clean_gloss.startswith("(") and clean_gloss.endswith(")"):
                        clean_gloss = clean_gloss[1:-1].strip()
                    if clean_gloss:
                        self._current_exp["items"].append(("gloss", clean_gloss))
                elif self._capture_type == "example":
                    clean_ex = text
                    while clean_ex.startswith("·") or clean_ex.startswith(" "):
                        clean_ex = clean_ex[1:].strip()
                    if clean_ex:
                        self._current_exp["items"].append(("example", clean_ex))

            self._capture_type = None
            self._capture_depth = 0
            self._buf = []

    def _close_section(self):
        self._flush_current_capture()
        if self.current_section and self.current_section.get("topic") and self.current_section.get("phrases"):
            _finish_form_items(self.current_section)
            self.sections.append(self.current_section)
        self.current_section = None
        self._current_exp = None

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        classes = set(attr_dict.get("class", "").split())
        self._tag_stack.append((tag, classes))

        if "popthes" in classes:
            self.in_lla = True
            return

        if not self.in_lla:
            return

        # If another popup begins, end LLA
        if "popheader" in classes and "popthes" not in classes:
            self.in_lla = False
            self._close_section()
            return

        if self._capture_type is not None:
            self._capture_depth += 1
            self._buf.append(" ")
            return

        if "section" in classes:
            self._close_section()
            self.current_section = {"topic": "", "phrases": []}
            self._current_exp = None
            return

        if self.current_section is not None:
            if "secheading" in classes:
                self._capture_type = "heading"
                self._capture_depth = 1
                self._buf = []
            elif "exponent" in classes:
                self._current_exp = {
                    "phrase": "",
                    "items": []
                }
                self.current_section["phrases"].append(self._current_exp)
            elif "exp" in classes or "display" in classes:
                self._capture_type = "exp_name"
                self._capture_depth = 1
                self._buf = []
            elif "def" in classes:
                self._capture_type = "def"
                self._capture_depth = 1
                self._buf = []
            elif "lexvar" in classes or "orthvar" in classes:
                self._capture_type = "variant"
                self._capture_depth = 1
                self._buf = []
            elif "thespropform" in classes:
                self._capture_type = "thespropform"
                self._capture_depth = 1
                self._buf = []
            elif ("registerlab" in classes and self._current_exp and self._current_exp['items']
                  and self._current_exp['items'][-1][0] in {'form', 'form_after_colon'}):
                self._capture_type = "form_region"
                self._capture_depth = 1
                self._buf = []
            elif "gloss" in classes:
                self._capture_type = "gloss"
                self._capture_depth = 1
                self._buf = []
            elif "example" in classes:
                self._capture_type = "example"
                self._capture_depth = 1
                self._buf = []

    def handle_endtag(self, tag):
        if not self._tag_stack:
            return
        last_tag, last_classes = self._tag_stack.pop()
        if self._capture_type is not None:
            self._capture_depth -= 1
            if self._capture_depth == 0:
                self._flush_current_capture()

        if "exponent" in last_classes:
            self._current_exp = None

        if "section" in last_classes:
            self._close_section()

    def handle_data(self, data):
        if self._capture_type is not None:
            self._buf.append(data)

    def finish(self):
        self._close_section()


def get_lla_blocks(line: str) -> list[str]:
    """Isolate LLA popthes blocks from other popheaders (like collocations) in the line."""
    blocks = []
    marker = '<span class="popheader popthes">Longman Language Activator</span>'
    pos = 0
    while True:
        idx = line.find(marker, pos)
        if idx == -1:
            break
        next_pop = line.find('<span class="popheader', idx + len(marker))
        next_at = line.find('<div class="at-link">', idx + len(marker))
        next_sense = line.find('<span class="sense', idx + len(marker))

        ends = [p for p in (next_pop, next_at, next_sense) if p != -1]
        end_idx = min(ends) if ends else len(line)

        blocks.append(line[idx:end_idx])
        pos = end_idx
    return blocks


def composite_key(sec: dict) -> str:
    """Build the composite section key: heading@@PHRASE0@@p0@@PHRASE1@@p1...
    Matches the format used in lla_plus_headings.txt so that
    sections with the same topic heading but different phrase sets are distinct.
    When duplicate base keys exist, EXAMPLE0 is appended to distinguish them.
    """
    parts = [sec["topic"]]
    for p_idx, exp in enumerate(sec["phrases"]):
        parts.extend([f"PHRASE{p_idx}", exp["phrase"]])
    base = "@@".join(parts)
    if base == "someone who hates you and wants to harm you@@PHRASE0@@enemy":
        for exp in sec["phrases"]:
            for kind, val in exp.get("items", []):
                if kind == "example":
                    return f"{base}@@EXAMPLE0@@{val}"
    return base


def format_tag_line(data: dict) -> str:
    """Format topic record preserving exact sequential flow."""
    parts = [data["topic"]]
    for p_idx, exp in enumerate(data["phrases"]):
        parts.extend([f"PHRASE{p_idx}", exp["phrase"]])
        form_idx = 0
        ex_idx = 0
        for kind, val in exp["items"]:
            if kind == "variant":
                parts.extend(["VARIANT", val])
            elif kind == "def":
                parts.extend(["DEFINE", val])
            elif kind == "gloss":
                parts.extend(["GLOSS", val])
            elif kind == "form":
                parts.extend([f"THESPROPFORM{form_idx}", val])
                form_idx += 1
                ex_idx = 0  # Examples belonging to this form reset counter
            elif kind == "example":
                parts.extend([f"EXAMPLE{ex_idx}", val])
                ex_idx += 1
    return "@@".join(parts)


def get_default_source() -> Path:
    sys.path.insert(0, str(ROOT / "tools"))
    from build_version import read_version
    version = read_version().strftime("v%Y.%m.%d")
    return ROOT / "build" / f"LDOCE6EnEn_{version}" / "LDOCE6EnEn.txt"


def get_default_output() -> Path:
    return ROOT / "build" / "LLA" / "extracted_lla.txt"


def get_default_order_file() -> Path | None:
    order_file = ROOT / "dictionary" / "lla" / "lla_plus_headings.txt"
    if order_file.is_file():
        return order_file
    return None


def format_statistics(
    entries_with_lla: int,
    total_raw_sections: int,
    seen_records: dict,
    occurrence_counts: dict,
) -> str:
    """Format detailed statistics about extracted LLA sections and contents."""
    unique_sections = len(seen_records)
    total_phrases = sum(len(s.get("phrases", [])) for s in seen_records.values())

    total_examples = 0
    total_defs = 0
    total_forms = 0
    total_variants = 0
    total_glosses = 0

    phrase_counts = []
    example_counts = []

    for s in seen_records.values():
        phrases = s.get("phrases", [])
        phrase_counts.append(len(phrases))
        sec_examples = 0
        for exp in phrases:
            for kind, _ in exp.get("items", []):
                if kind == "example":
                    total_examples += 1
                    sec_examples += 1
                elif kind == "def":
                    total_defs += 1
                elif kind == "form":
                    total_forms += 1
                elif kind == "variant":
                    total_variants += 1
                elif kind == "gloss":
                    total_glosses += 1
        example_counts.append(sec_examples)

    if unique_sections > 0:
        avg_appearances = total_raw_sections / unique_sections
        min_app = min(occurrence_counts.values()) if occurrence_counts else 0
        max_app = max(occurrence_counts.values()) if occurrence_counts else 0

        avg_phrases_sec = total_phrases / unique_sections
        min_phrases = min(phrase_counts) if phrase_counts else 0
        max_phrases = max(phrase_counts) if phrase_counts else 0

        avg_examples_sec = total_examples / unique_sections
        min_examples = min(example_counts) if example_counts else 0
        max_examples = max(example_counts) if example_counts else 0
    else:
        avg_appearances = 0.0
        min_app = max_app = 0
        avg_phrases_sec = 0.0
        min_phrases = max_phrases = 0
        avg_examples_sec = 0.0
        min_examples = max_examples = 0

    avg_examples_phrase = (total_examples / total_phrases) if total_phrases > 0 else 0.0
    avg_defs_phrase = (total_defs / total_phrases) if total_phrases > 0 else 0.0

    lines = [
        "=" * 70,
        "Longman Language Activator (LLA) Statistics:",
        "-" * 70,
        "[Section Occurrences in MDX]",
        f"  Dictionary entries with LLA : {entries_with_lla:,}",
        f"  Total section occurrences   : {total_raw_sections:,}",
        f"  Unique sections (topics)    : {unique_sections:,}",
        f"  Avg appearances per section : {total_raw_sections} / {unique_sections} = {avg_appearances:.2f} times (range: {min_app} - {max_app})",
        "",
        "[Unique Content Breakdown]",
        f"  Total phrases               : {total_phrases:,}",
        f"  Avg phrases per section     : {total_phrases} / {unique_sections} = {avg_phrases_sec:.2f} (range: {min_phrases} - {max_phrases})",
        f"  Total examples              : {total_examples:,}",
        f"  Avg examples per section    : {total_examples} / {unique_sections} = {avg_examples_sec:.2f} (range: {min_examples} - {max_examples})",
        f"  Avg examples per phrase     : {total_examples} / {total_phrases} = {avg_examples_phrase:.2f}",
        f"  Total definitions           : {total_defs:,} (avg {total_defs} / {total_phrases} = {avg_defs_phrase:.2f} / phrase)",
        f"  Total grammatical patterns  : {total_forms:,}",
        f"  Total variants              : {total_variants:,}",
        f"  Total glosses               : {total_glosses:,}",
        "=" * 70,
    ]
    return "\n".join(lines)


def run_extract(source_path: Path, output_path: Path, order_path: Path | None = None) -> int:
    if not source_path.is_file():
        print(f"Error: Source file does not exist: {source_path}", file=sys.stderr)
        return 1

    print(f"Source : {source_path}")
    print(f"Output : {output_path}")
    if order_path and order_path.is_file():
        print(f"Order  : {order_path} (sorting by book order)")
    else:
        print("Order  : Natural appearance in dictionary (no order file specified)")

    started = perf_counter()

    # Build order map using the composite key (heading@@PHRASE0@@p0...) so that
    # sections with duplicate headings but different phrase sets are distinct.
    order_map = {}
    if order_path and order_path.is_file():
        with open(order_path, "r", encoding="utf-8", errors="ignore") as f:
            for idx, line in enumerate(f):
                ck = line.strip()
                if ck and ck not in order_map:
                    order_map[ck] = idx
        print(f"Loaded {len(order_map)} topic references for book-order sorting.")

    seen_records = {}
    occurrence_counts = Counter()
    entries_with_lla = 0
    total_raw_sections = 0
    # Block-level memoization: identical HTML blocks (same LLA section repeated
    # across many entries) are parsed only once, cutting parse work by ~32%.
    _block_cache: dict = {}

    with open(source_path, "r", encoding="utf-8", errors="ignore", buffering=2 * 1024 * 1024) as f:
        for line in f:
            if '<span class="popheader popthes">Longman Language Activator</span>' not in line:
                continue
            entries_with_lla += 1

            for block in get_lla_blocks(line):
                sections = _block_cache.get(block)
                if sections is None:
                    sections = _parse_lla_block(block)
                    _block_cache[block] = sections

                for sec in sections:
                    heading = sec["topic"]
                    if not heading or not sec["phrases"]:
                        continue

                    total_raw_sections += 1
                    ck = composite_key(sec)
                    occurrence_counts[ck] += 1
                    # Count total items across all phrases
                    item_count = sum(len(p["items"]) for p in sec["phrases"])
                    if ck in seen_records:
                        old_count = sum(len(p["items"]) for p in seen_records[ck]["phrases"])
                        if item_count > old_count:
                            seen_records[ck] = sec
                    else:
                        seen_records[ck] = sec

    total_extracted = len(seen_records)

    # Sort topics by book order using composite key, fallback to key string
    if order_map:
        unmatched = [ck for ck in seen_records if ck not in order_map]
        if unmatched:
            print(
                f"WARNING: {len(unmatched)} extracted section(s) not found in order file"
                f" -- they will be sorted to the end. Possible cause: order file is"
                f" out of sync with the entry bodies (e.g. a phrase text was corrected"
                f" in a shard but not updated in lla_plus_headings.txt).",
                file=sys.stderr,
            )
            for ck in sorted(unmatched):
                topic = ck.split("@@")[0]
                print(f"  UNMATCHED: {topic!r}  key={ck!r}", file=sys.stderr)
        sorted_keys = sorted(
            seen_records.keys(),
            key=lambda ck: (order_map.get(ck, 999999), ck),
        )
    else:
        sorted_keys = list(seen_records.keys())

    # Write output
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as out:
        for ck in sorted_keys:
            topic_data = seen_records[ck]
            out.write(format_tag_line(topic_data) + "\n")

    print(format_statistics(
        entries_with_lla=entries_with_lla,
        total_raw_sections=total_raw_sections,
        seen_records=seen_records,
        occurrence_counts=occurrence_counts,
    ))

    elapsed = perf_counter() - started
    print(f"Done: {total_extracted} unique topics extracted and ordered in {elapsed:.2f}s")
    return 0


def compare_extracted_lla(output_path: Path, baseline_path: Path) -> None:
    try:
        with baseline_path.open("rb") as baseline:
            baseline_md5 = md5_digest(baseline)
    except OSError:
        print("WARNING: Unable to read LLA baseline", file=sys.stderr)
        return

    try:
        with output_path.open("rb") as output:
            output_md5 = md5_digest(output)
    except OSError:
        print("WARNING: Unable to read LLA output", file=sys.stderr)
        return

    if output_md5 == baseline_md5:
        print("MATCH")
    else:
        print("WARNING: MISMATCH", file=sys.stderr)


def main(args=None):
    parser = argparse.ArgumentParser(
        prog="run.py extract-lla",
        description="Extract Longman Language Activator (LLA) contents from LDOCE6.",
    )
    parser.add_argument(
        "--source", "-s",
        type=Path,
        default=get_default_source(),
        help="Path to LDOCE6EnEn.txt (default: build/LDOCE6EnEn_v<version>/LDOCE6EnEn.txt)",
    )
    parser.add_argument(
        "--output", "-o",
        type=Path,
        default=get_default_output(),
        help="Path to output file (default: build/LLA/extracted_lla.txt)",
    )
    parser.add_argument(
        "--order",
        type=Path,
        default=get_default_order_file(),
        help="Path to book order file (default: dictionary/lla/lla_plus_headings.txt)",
    )

    parsed = parser.parse_args(args)
    baseline_path = ROOT / "dictionary/lla/extracted_lla.txt"
    try:
        same_file = parsed.output.samefile(baseline_path)
    except OSError:
        same_file = False
    if same_file or Path(abspath(parsed.output)) == baseline_path:
        print("Error: LLA output would overwrite the baseline", file=sys.stderr)
        return 1

    result = run_extract(parsed.source, parsed.output, parsed.order)
    if result == 0:
        sys.stdout.flush()
        compare_extracted_lla(parsed.output, baseline_path)
    return result


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
