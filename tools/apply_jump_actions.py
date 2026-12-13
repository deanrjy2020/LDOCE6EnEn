#!/usr/bin/env python3
"""ONE-TIME executor for the reviewed 2026-12-12 jumps/links action list.

This is not a general-purpose tool.  It contains hard-coded, list-specific
behaviour for that one list: ``SEMANTIC_DROPS``, the lane-to-file map, the
Chinese/English notes regexes, and notes-triggered one-off edits in
``handle_adjust_jump`` (draw attention, macaroni, geo labels, preview/gloss
fills, typo fixes).  Do not reuse it for another list without removing or
re-reviewing every hard-coded rule, and do not re-run the 2026-12-12 list
against post-state data as a recovery mechanism: the five action categories
are regression-tested to change nothing on a second run, but J line-number
references are baseline-dependent and drift after execution.

The action list is an external, one-time reviewed artefact (it is not kept in
the repository).  Each row is one action: pure_add, pure_delete, atomic_rekey,
add_sense_row or adjust_target against one exact key in one target file under
dictionary/entries-jumps/ or dictionary/entries-links/.

Design rules (宁可少做不可做错):
* Default is a dry run: simulate everything, write only the JSON report.
  ``--apply`` writes the changed TXT files.  All outputs are first staged to
  temporary files in their target directories (with backups of the
  originals) and only then renamed into place; a staging or rename failure
  rolls already-replaced files back, so no mixed old/new state is left.
  The report is renamed into place only after the data files are written
  (it is staged beforehand so an unwritable report path fails before any
  data file is touched).  If the final report rename itself fails, the data
  is already applied and the exit code / stdout say so.
* Actions execute in category phases (adjust, add, add-sense, rekey,
  delete; jumps before links) against the simulated state, so list order
  within a phase is kept but phases reorder across categories.  Each
  action is transactional: if it is dropped, every change it made is
  rolled back.  An action that cannot be landed safely is dropped with a
  recorded reason and the remaining actions still execute (fail-soft per
  action, fail-fast on malformed input: unknown category/target file,
  duplicate action_id, missing columns, truncated records, and newline or
  ``</>`` record-format injection in key-bearing fields).  An unexpected
  (non-Drop) exception inside an action is captured as a ``fatal`` result
  for that action, the action is rolled back, and nothing is written.
* Refline rows are copied verbatim from an existing card carrying the same
  anchor whenever possible.  Only when no card carries the anchor is a row
  synthesised from the body sense (anchor verified in the host shard).
  ``adjust_target`` may additionally fill a preview gloss from the body,
  add a geo label, or fix a label/typo named in the notes.
* Deletion scope, exactly as implemented: ``pure_delete`` touches only its
  target_file.  Everything else is deliberately wider: deleting a paired
  old key (atomic_rekey, delete-side, add_sense_row atomic delete) removes
  same-key aliases from *all* links files and matching-anchor rows from
  same-key cards in *all* jumps files (a single-row card in the target
  jumps file may be deleted whole); upgrading a same-key redirect to a
  card removes that redirect from all links files; creating a link moves
  a same-key link out of other links files; ``adjust_target`` on jumps
  edits every same-key card in all jumps files, not only target_file.
  Anchor mismatch never deletes a card.  Row-only notes
  (只删/只去/只撤/不删卡) keep the card, removing one duplicate row when
  the anchor repeats.  A delete-side action whose exact old key no longer
  exists is dropped/noop and never falls back to deleting the paired key
  (which annotates the surviving card).
* After all actions, inbound redirects left pointing at cards deleted by
  this batch are repointed to the rekey successor when one exists,
  otherwise co-deleted; redirects created by this batch that collide or
  dangle are removed and their action marked dropped.  Pre-existing
  (stock) links are never deleted by the repair pass.  Every repair is
  recorded in the report.
* Post-state is self-checked (dead redirects, StripKey collisions, sort
  order, parenthesis/ellipsis keys, new slash aliases) before writing.
  ``plan`` returns no outputs at all when any fatal check or fatal action
  is present.  Only files whose parsed records actually changed are
  output: a file that differs from the canonical encoding only in format
  (CRLF, record order) is never rewritten; a file that is output is
  rewritten whole, sorted and normalised.
"""
import argparse
import collections
import csv
import json
import os
import re
import stat
import sys
import tempfile
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lookup_keys import lookup_key  # noqa: E402

HEADER = ('<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css">'
          '<div class="entry"><div class="phrvbref">\n')
FOOTER = '</div></div>\n'
ANCHOR_HASH = '6504937708254a64972bf4d4ccdfcc9d'
ANCHOR_TOKEN_RE = re.compile(r'[A-Za-z][\w]*_s\d+')
HREF_RE = re.compile(r'href="entry://([^"#]+)(?:#([^"]+))?"')
SPAN_CLASS_BY_FILE = {
    'lexical_units.txt': 'lexunit',
    'collocations.txt': 'collo',
    'prep_collocations.txt': 'propformprep',
    'propforms.txt': 'propform',
    'phrasal_verbs.txt': 'entryhead',
}
# ONE-TIME (2026-12-12 list only): actions dropped on semantic review
# before execution (see report reason).
SEMANTIC_DROPS = {
    ('f6front-0109', 'contract for'): 'contract for: @@@LINK target (contract a marriage/alliance) '
                    'contradicts evidence (contract with somebody for); current '
                    'redirect already reaches contract_2_s3, keep it',
    ('f6front-0162', 'ferry to'): 'ferry to: @@@LINK target (ferry across) contradicts evidence '
                    '(ferry from something to); current redirect already reaches '
                    'ferry_2_s1, keep it',
}
ROW_ONLY_RE = re.compile(
    r'只删|只去|只撤|row only|one duplicate|duplicate refline|duplicate row|'
    r'不删卡|不要删卡|不删键|not the card|只删.*行|删.*一行|one row|only row', re.I)
CATEGORIES = {'pure_add', 'pure_delete', 'atomic_rekey', 'add_sense_row',
              'adjust_target'}
JUMP_FILES = {'phrasal_verbs.txt', 'lexical_units.txt', 'collocations.txt',
              'prep_collocations.txt', 'propforms.txt',
              'lookup_collisions.txt', 'spelling_variants.txt'}
LINK_FILES = {'spelling_variant_links.txt', 'phrasal_verb_links.txt',
              'lexical_unit_links.txt', 'collocation_links.txt',
              'prep_collocation_links.txt', 'propform_links.txt'}
DELETE_SIDE_RE = re.compile(r'delete side|no new key|no corresponding new key', re.I)


def read_records(path):
    """Parse a records file strictly; fail fast on truncation.

    Every record must end with the ``</>`` terminator line.  A truncated
    tail record is an error, never silently repaired by re-encoding.
    CRLF line endings are accepted (and normalised in memory only)."""
    text = path.read_bytes().decode('utf-8').replace('\r\n', '\n')
    if '\r' in text:
        raise ValueError(f'Unexpected bare CR: {path}')
    if not text:
        return {}
    if not text.endswith('</>\n'):
        raise ValueError(f'Truncated record in {path}: '
                         f'missing </> terminator at end of file')
    records = {}
    for record in text[:-len('</>\n')].split('</>\n'):
        if not record:
            raise ValueError(f'Empty record in {path}')
        key, sep, body = record.partition('\n')
        if not sep:
            raise ValueError(f'Malformed record without body in {path}: '
                             f'{key!r}')
        if not key or key != key.strip():
            raise ValueError(f'Malformed record key in {path}: {key!r}')
        if key in records:
            raise ValueError(f'Duplicate key in {path}: {key}')
        records[key] = body
    return records


def validate_key_text(value, action_id, field):
    """Fail fast on record-format injection in a key-bearing field.

    A newline or ``</>`` in a key would split the written file into
    forged records; a leading ``@@@LINK=`` would forge a redirect."""
    if any(mark in value for mark in ('\n', '\r', '\t', '</>')) \
            or value.lstrip().startswith('@@@LINK='):
        raise ValueError(f'{action_id}: {field} contains a newline, tab, '
                         f'</> or @@@LINK= (record-format injection): '
                         f'{value!r}')


def encode_records(records):
    return ''.join(key + '\n' + body + '</>\n'
                   for key, body in sorted(records.items(),
                                           key=lambda item: item[0].casefold())
                   ).encode('utf-8')


def refline_rows(body):
    return [line for line in body.splitlines(keepends=True)
            if line.startswith('<div class="refline">')]


def row_anchors(line):
    return [frag[len(ANCHOR_HASH) + 1:]
            if frag.startswith(ANCHOR_HASH + '_') else frag
            for _host, frag in HREF_RE.findall(line) if frag]


def row_host(line):
    match = HREF_RE.search(line)
    return match.group(1) if match else ''


def row_span_text(line):
    match = re.search(r'<span class="(?:lexunit|collo|propformprep|propform|phrvbhwd)">'
                      r'(.*?)</span>', line)
    if not match:
        match = re.search(r'<span class="refhwd">(.*?)</span>', line)
    if not match:
        return ''
    return re.sub(r'<[^>]+>', '', match.group(1)).strip()


def row_identity(line):
    """Anchor + definition identity: same-anchor rows with distinct
    glosses (boiling hot weather vs liquid) are distinct senses."""
    gloss = re.search(r'<span class="(?:def|gloss)">(.*?)</span>\s*</div>',
                      line, re.S)
    text = re.sub(r'<[^>]+>', '', gloss.group(1)).strip() if gloss else ''
    return (tuple(row_anchors(line)), text)


def card_body(rows):
    return HEADER + ''.join(rows) + FOOTER


def clean_paired(part):
    part = part.strip().strip('`').strip()
    part = re.sub(r'\s*\([^)]*\)\s*$', '', part).strip()
    return part


def anchor_tokens(text):
    seen = []
    for match in re.finditer(r'([A-Za-z][\w]*_s\d+)((?:/s\d+)+)?', text or ''):
        token = match.group(1)
        tokens = [token]
        if match.group(2):  # shorthand quarter_1_s4/s5 -> both anchors
            stem = token.rsplit('_s', 1)[0]
            tokens += [f'{stem}_{suffix}'
                       for suffix in match.group(2).split('/') if suffix]
        for item in tokens:
            if item not in seen:
                seen.append(item)
    return seen


class Drop(Exception):
    """Action cannot be landed safely; drop it with this reason."""


class State:
    def __init__(self, project):
        self.project = Path(project)
        self.jumps = {p.name: read_records(p)
                      for p in sorted((self.project / 'entries-jumps').glob('*.txt'))}
        self.links = {p.name: read_records(p)
                      for p in sorted((self.project / 'entries-links').glob('*.txt'))}
        # Parsed originals: plan() outputs only files whose records
        # actually changed, never format-only (CRLF/order) differences.
        self.original_jumps = {fn: dict(r) for fn, r in self.jumps.items()}
        self.original_links = {fn: dict(r) for fn, r in self.links.items()}
        manifest_path = self.project / 'manifest.json'
        self.manifest_keys = set()
        self.host_shards = collections.defaultdict(list)
        if not manifest_path.is_file():
            raise ValueError(f'manifest.json missing under {project}; '
                             f'refusing to run (stock links would look dead)')
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        for chunk in manifest['chunks']:
            for record in chunk['records']:
                self.manifest_keys.add(record['key'].casefold())
                self.host_shards[record['key'].casefold()].append(chunk['file'])
        self._shard_cache = {}
        self._body_cache = {}
        # Source pool of refline rows by anchor token (original cards; rows
        # stay available verbatim even after their card is deleted).
        self.anchor_rows = collections.defaultdict(list)
        for filename, records in self.jumps.items():
            for key, body in records.items():
                for line in refline_rows(body):
                    for token in row_anchors(line):
                        self.anchor_rows[token].append((filename, key, line))
        self.successor = {}          # deleted card cf -> new key (rekey)
        self.deleted_cause = {}      # deleted card/link cf -> action_id
        self.manifest_folded = {lookup_key(k) for k in self.manifest_keys}
        self.created_links = {}      # (file, key) -> action_id
        self.created_cards = {}      # (file, key) -> action_id
        self.repairs = []
        self.trimmed_cards = set()  # (file, key) already row-trimmed

    # -- lookups ---------------------------------------------------------
    def jump_locations(self, key):
        cf = key.casefold()
        return [(fn, k) for fn, records in self.jumps.items()
                for k in records if k.casefold() == cf]

    def link_locations(self, key):
        cf = key.casefold()
        return [(fn, k) for fn, records in self.links.items()
                for k in records if k.casefold() == cf]

    def jump_key_set(self):
        return {k.casefold() for records in self.jumps.values() for k in records}

    def link_target(self, filename, key):
        return self.links[filename][key].removeprefix('@@@LINK=').strip()

    # -- body / anchor verification --------------------------------------
    def host_bodies(self, host):
        cf = host.casefold()
        if cf in self._body_cache:
            return self._body_cache[cf]
        bodies = []
        for shard in dict.fromkeys(self.host_shards.get(cf, [])):
            if shard not in self._shard_cache:
                if len(self._shard_cache) > 24:
                    self._shard_cache.clear()
                path = self.project / shard
                self._shard_cache[shard] = (path.read_text(encoding='utf-8')
                                            if path.is_file() else '')
            for record in self._shard_cache[shard].split('\n</>\n'):
                key, _, body = record.partition('\n')
                if key.casefold() == cf:
                    bodies.append(body.replace('\n', ''))
        self._body_cache[cf] = bodies
        return bodies

    def anchor_in_body(self, host, token):
        needle = f'<a name="{ANCHOR_HASH}_{token}"></a>'
        return any(needle in body for body in self.host_bodies(host))

    def body_def(self, host, token):
        needle = f'<a name="{ANCHOR_HASH}_{token}"></a>'
        for body in self.host_bodies(host):
            pos = body.find(needle)
            if pos != -1:
                def_html = enclosing_def(body, pos)
                if def_html:
                    text = re.sub(r'<[^>]+>', '', def_html).strip()
                    if text.endswith((' of', ' the', ' a', ' to')):
                        full = re.search(r'<span class="fullform">(.*?)</span>',
                                         body[pos:pos + 2000], re.S)
                        if full:
                            def_html = def_html.removesuffix('</span>') + \
                                full.group(1) + '</span>'
                    return def_html
                cross = re.search(r'<span class="crossref">.*?<span class="refhwd">'
                                  r'(.*?)</span>', body[pos:pos + 2000], re.S)
                if cross:
                    target = re.sub(r'<[^>]+>', '', cross.group(1)).strip()
                    return f'<span class="def"> see {escape(target)}</span>'
                return ''
        return ''

    def body_defs(self, host, token):
        needle = f'<a name="{ANCHOR_HASH}_{token}"></a>'
        for body in self.host_bodies(host):
            pos = body.find(needle)
            if pos != -1:
                segment = body[pos:pos + 2500]
                return [extract_span(segment, m.start())
                        for m in re.finditer(r'<span class="def">', segment)][:4]
        return []

    # -- refline sourcing --------------------------------------------------
    def source_row(self, token, action, prefer_keys=()):
        """Best existing refline carrying ``token`` for this action."""
        candidates = self.anchor_rows.get(token, [])
        if not candidates:
            return None
        exact = action['exact_key'].casefold()
        target_file = Path(action['target_file']).name
        prefer = {k.casefold() for k in prefer_keys if k}

        def score(item):
            filename, card, line = item
            text = row_span_text(line).casefold()
            value = 0
            if card.casefold() in prefer:
                value += 90
            if filename == target_file:
                value += 40
            if card.casefold() == exact:
                value += 100
            if exact and (exact in text or text in exact):
                value += 25
            # Prefer a span naming all the exact key's words (business
            # trip -> business/school/etc trip, not day trip).
            exact_words = [w for w in re.split(r'[\s/]+', exact) if w]
            if exact_words and all(w in text for w in exact_words):
                value += 30
            value += 3 * len(set(exact_words) & set(re.split(r'[\s/]+', text)))
            # Branch of a slash phrase matching the exact key.
            if any(part.strip() == exact for part in text.split('/')):
                value += 20
            if '/' not in card:
                value += 5
            return value

        return max(candidates, key=score)[2]

    def synthesise_row(self, token, action):
        """Build a refline from the body sense when no card carries it."""
        slug = re.sub(r'(_\d+)?_s\d+$', '', token)
        host_candidates = [slug, slug.replace('_', ' '), slug.replace('_', '-'),
                           'the ' + slug.replace('_', ' ')]
        host = body = None
        for candidate in host_candidates:
            for text in self.host_bodies(candidate):
                if f'<a name="{ANCHOR_HASH}_{token}"></a>' in text:
                    host, body = candidate, text
                    break
            if host:
                break
        if host is None:
            raise Drop(f'anchor {token} not found in body (host slug {slug!r})')
        # Display key as written in the manifest when available.
        display_host = host
        pos = body.index(f'<a name="{ANCHOR_HASH}_{token}"></a>')
        sense = body[pos:pos + 6000]
        span_class = SPAN_CLASS_BY_FILE.get(Path(action['target_file']).name, 'lexunit')
        if span_class == 'entryhead':
            match = re.search(r'<span class="entryhead">', sense)
            if not match:
                raise Drop(f'no entryhead after anchor {token}')
            entryhead = extract_span(sense, match.start())
            return (f'<div class="refline"><span class="crossref">'
                    f'<span class="neutral">➔ </span>'
                    f'<a href="entry://{display_host}#{ANCHOR_HASH}_{token}">'
                    f'{entryhead}<span class="neutral"> at </span>'
                    f'<span class="refhwd">{escape(display_host)}</span></a></span></div>\n')
        raw_text, labels = '', ''
        match = re.search(rf'<span class="{span_class}">', sense)
        if match:
            span_html = extract_span(sense, match.start())
            inner = span_html[len(f'<span class="{span_class}">'):-len('</span>')]
            raw_text, labels = split_span_inner(inner)
        exact = action['exact_key']
        if not raw_text or (exact.casefold() not in raw_text.casefold()
                            and raw_text.casefold() not in exact.casefold()):
            # The sense span (if any) names a different phrase; display the
            # exact key itself rather than an unrelated source phrase.
            raw_text, labels = exact, ''
        def_html = enclosing_def(body, pos)
        def_suffix = (f'<span class="neutral"> — </span>{def_html}' if def_html else '')
        return (f'<div class="refline"><span class="crossref">'
                f'<span class="neutral">➔ </span>'
                f'<a href="entry://{display_host}#{ANCHOR_HASH}_{token}">'
                f'<span class="{span_class}">{escape(raw_text)}</span>{labels}'
                f'<span class="neutral"> at </span>'
                f'<span class="refhwd">{escape(display_host)}</span></a></span>'
                f'{def_suffix}</div>\n')

    def rows_for_anchors(self, tokens, action, prefer_keys=()):
        rows = []
        for token in tokens:
            line = self.source_row(token, action, prefer_keys)
            if line is None:
                line = self.synthesise_row(token, action)
            else:
                host = row_host(line)
                if host and self.host_shards and not self.anchor_in_body(host, token):
                    raise Drop(f'anchor {token} not in host {host!r} body')
            if line not in rows:
                rows.append(line)
        return rows


def extract_span(html, start):
    """Return the balanced <span ...>...</span> starting at ``start``."""
    depth = 0
    i = start
    while i < len(html):
        if html.startswith('<span', i) and html[i + 5] in ' >':
            depth += 1
            i = html.index('>', i) + 1
        elif html.startswith('</span>', i):
            depth -= 1
            i += len('</span>')
            if depth == 0:
                return html[start:i]
        else:
            i += 1
    return html[start:]


LABEL_CLASSES = {'registerlab', 'geo', 'variant', 'brevariant', 'amevariant',
                 'gram', 'inflections'}


def split_span_inner(inner):
    labels, parts, pos = [], [], 0
    while pos < len(inner):
        lt = inner.find('<', pos)
        if lt == -1:
            parts.append(inner[pos:])
            break
        parts.append(inner[pos:lt])
        if inner.startswith('<span', lt):
            span_html = extract_span(inner, lt)
            match = re.match(r'<span class="([^"]+)">', span_html)
            cls = match.group(1).split()[0] if match else ''
            if cls in LABEL_CLASSES:
                if span_html.count(')') > span_html.count('(') \
                        and span_html.endswith(')</span>'):
                    span_html = span_html[:-len(')</span>')] + '</span>'
                labels.append(span_html)
            elif cls != 'neutral':
                parts.append(re.sub(r'<[^>]+>', '', span_html))
            pos = lt + len(span_html)
        else:
            gt = inner.find('>', lt)
            pos = gt + 1 if gt != -1 else lt + 1
    raw = ' '.join(''.join(parts).split())
    if raw.count(')') > raw.count('(') and raw.endswith(')'):
        raw = raw[:-1].rstrip()
    return raw, ''.join(labels)


def enclosing_def(body, pos):
    """First def of the sense/subsense container enclosing ``pos``."""
    # Walk backwards over span tags tracking depth, like the generators.
    depth = 0
    i = pos
    while i > 0:
        lt = body.rfind('<', 0, i)
        if lt == -1:
            break
        if body.startswith('</span>', lt):
            depth += 1
        elif body.startswith('<span', lt):
            if depth == 0:
                match = re.match(r'<span class="([^"]+)">', body[lt:])
                cls = match.group(1).split()[0] if match else ''
                if cls in {'sense', 'subsense', 'phrvbentry'}:
                    container = extract_span(body, lt)
                    return direct_def(container)
                if cls in {'collobox', 'thesbox', 'usagebox', 'grambox'}:
                    return ''
            else:
                depth -= 1
        i = lt
    # Fallback: first def shortly after the anchor.
    match = re.search(r'<span class="def">', body[pos:pos + 3000])
    if match:
        return extract_span(body, pos + match.start())
    return ''


def direct_def(container):
    gt = container.find('>')
    depth, i, first_sub = 1, gt + 1, None
    while i < len(container) and depth > 0:
        if container.startswith('<span', i) and container[i + 5] in ' >':
            if depth == 1 and container.startswith('<span class="def">', i):
                return extract_span(container, i)
            if depth == 1 and first_sub is None and \
                    re.match(r'<span class="subsense(?:\s[^"]*)?">', container[i:]):
                first_sub = extract_span(container, i)
            depth += 1
            i += 5
        elif container.startswith('</span>', i):
            depth -= 1
            i += 7
        else:
            i += 1
    return direct_def(first_sub) if first_sub else ''


# --------------------------------------------------------------------------
# Action execution
# --------------------------------------------------------------------------

# ONE-TIME (2026-12-12 list only): lane -> jumps file for J references.
LANE_JUMP_FILE = {
    'f3front': 'lexical_units.txt', 'f3tail': 'lexical_units.txt',
    'f4front': 'collocations.txt', 'f4tail': 'collocations.txt',
    'f5': 'prep_collocations.txt', 'f6front': 'propforms.txt',
    'f6tail': 'propforms.txt',
}


class Executor:
    def __init__(self, state, actions):
        self.state = state
        self.actions = actions
        self.results = {}   # action_id -> dict(status, reason, changes)
        # Original file lines for J/L references.
        self.orig_lines = {}
        for folder in ('entries-jumps', 'entries-links'):
            for path in sorted((state.project / folder).glob('*.txt')):
                self.orig_lines[path.name] = path.read_text(
                    encoding='utf-8').splitlines()

    # -- small state mutators (record changes) -----------------------------
    def add_card_rows(self, filename, key, rows, action, changes,
                      allow_same_anchor=False):
        records = self.state.jumps.setdefault(filename, {})
        existing_key = next((k for k in records if k.casefold() == key.casefold()), None)
        if existing_key is None:
            records[key] = card_body(rows)
            self.state.created_cards[(filename, key)] = action['action_id']
            changes.append(f'create card {filename}:{key} ({len(rows)} rows)')
            return True
        body = records[existing_key]
        present = {row_identity(line) for line in refline_rows(body)}
        present_anchors = {t for line in refline_rows(body)
                           for t in row_anchors(line)}
        new_rows = [r for r in rows if r not in body
                    and row_identity(r) not in present
                    and (allow_same_anchor
                         or not set(row_anchors(r)) & present_anchors)]
        if not new_rows:
            return False
        if not body.endswith(FOOTER):
            raise Drop(f'existing card {filename}:{existing_key} does not '
                       f'end with the card footer; not edited')
        records[existing_key] = body.removesuffix(FOOTER) + ''.join(new_rows) + FOOTER
        changes.append(f'add {len(new_rows)} row(s) to {filename}:{existing_key}')
        return True

    def delete_link(self, filename, key, action, changes, why=''):
        del self.state.links[filename][key]
        self.state.deleted_cause[key.casefold()] = action['action_id']
        changes.append(f'delete link {filename}:{key}' + (f' ({why})' if why else ''))

    def delete_card_or_rows(self, filename, key, tokens, action, changes,
                            whole=False, row_only=False):
        """Delete a card, or only its matching-anchor rows if others remain.

        Anchor mismatch never deletes a card.  With ``row_only`` the card
        always survives: matching rows go, except that when every row
        matches and the anchor repeats, one row is kept (duplicate-row
        removal, e.g. snap on keeps the phrasal-verb row)."""
        records = self.state.jumps[filename]
        body = records[key]
        rows = refline_rows(body)
        if whole and not row_only:
            del records[key]
            self.state.deleted_cause[key.casefold()] = action['action_id']
            changes.append(f'delete card {filename}:{key}')
            return 'card'
        if not tokens or not rows:
            if row_only:
                changes.append(f'keep card {filename}:{key}: row-only '
                               f'delete without anchor token')
                return 'kept'
            del records[key]
            self.state.deleted_cause[key.casefold()] = action['action_id']
            changes.append(f'delete card {filename}:{key}')
            return 'card'
        matching = [r for r in rows if set(row_anchors(r)) & set(tokens)]
        keep = [r for r in rows if r not in matching]
        if not matching:
            changes.append(f'keep card {filename}:{key}: no row matches '
                           f'{tokens} (anchor mismatch, not deleted)')
            return 'kept'
        if row_only and len(matching) >= 2:
            # Duplicate-anchor rows: remove the duplicates, keep the first
            # matching row plus every non-matching row (snap off keeps
            # snap_1_s1 and one snap_1_s15 row).
            keep = keep + matching[:1]
            # Preserve original row order.
            keep = [r for r in rows if r in keep]
            records[key] = card_body(keep)
            self.state.trimmed_cards.add((filename, key))
            changes.append(f'remove {len(matching) - 1} duplicate '
                           f'row(s) from {filename}:{key}, card kept')
            return 'rows'
        if row_only and not keep:
            changes.append(f'keep card {filename}:{key}: row-only delete '
                           f'would remove the whole card')
            return 'kept'
        if not keep:
            del records[key]
            self.state.deleted_cause[key.casefold()] = action['action_id']
            changes.append(f'delete card {filename}:{key} (all rows matched)')
            return 'card'
        records[key] = card_body(keep)
        self.state.trimmed_cards.add((filename, key))
        changes.append(f'remove {len(matching)} row(s) from '
                       f'{filename}:{key}, card kept with {len(keep)} row(s)')
        return 'rows'

    def delete_old_key(self, old, tokens, action, changes, protect_cf=()):
        """Delete a paired old key, scoped to the action's own senses.

        Unlike pure_delete this crosses files: same-key aliases are
        deleted from *all* links files, and same-key cards in *all*
        jumps files lose only rows whose anchor matches ``tokens``
        (same-key cards carrying other senses survive).  The one
        exception is a single-row card in the action's own target jumps
        file (the old truncated key being rekeyed), deleted whole."""
        if old.casefold() in protect_cf:
            changes.append(f'preserve paired key {old!r} (it is the target)')
            return 'preserved'
        links = self.state.link_locations(old)
        cards = self.state.jump_locations(old)
        if not links and not cards:
            if old.casefold() in self.state.deleted_cause:
                changes.append(f'paired old key {old!r} already deleted')
                return 'already'
            changes.append(f'paired old key {old!r} not found (baseline)')
            return 'missing'
        outcome = 'deleted'
        for filename, key in links:
            self.delete_link(filename, key, action, changes, 'paired old key')
        target_file = Path(action['target_file']).name
        for filename, key in cards:
            rows = refline_rows(self.state.jumps[filename][key])
            whole = (filename == target_file
                     and 'entries-jumps' in action['target_file']
                     and len(rows) <= 1 and not tokens)
            result = self.delete_card_or_rows(
                filename, key, tokens, action, changes, whole=whole)
            if result == 'kept':
                outcome = 'kept'
        return outcome

    # -- reference resolution ----------------------------------------------
    def line_ref_card(self, action):
        """Resolve a J#### reference to (filename, key, rows) in the baseline."""
        text = action['anchor_or_target'] + ' ' + action['notes']
        refs = re.findall(r'\bJumps\s*:\s*(\d+)|\bJ\s*:?\s*(\d+)\b', text)
        refs = [a or b for a, b in refs]
        if not refs:
            return None
        lane_file = LANE_JUMP_FILE.get(action['lane'])
        candidates = []
        for ref in refs:
            number = int(ref)
            for filename, lines in self.orig_lines.items():
                if filename not in self.state.jumps or number > len(lines):
                    continue
                key = lines[number - 1]
                # A key line is followed by the card header.
                if number < len(lines) and lines[number].startswith('<link rel='):
                    score = 10 if filename == lane_file else 0
                    if action['exact_key'].casefold() in key.casefold():
                        score += 5
                    candidates.append((score, filename, key))
        if not candidates:
            return None
        candidates.sort(reverse=True)
        _score, filename, key = candidates[0]
        # Rows from the original card (source pool equivalent).
        rows = []
        lines = self.orig_lines[filename]
        start = lines.index(key) if key in lines else None
        # Re-read original records for reliability.
        records = read_records(self.state.project / 'entries-jumps' / filename)
        if key in records:
            rows = refline_rows(records[key])
        return filename, key, rows

    def retained_rows_from_link(self, action):
        """Rows preserved when a same-key redirect is upgraded to a card."""
        rows, targets = [], []
        for filename, key in self.state.link_locations(action['exact_key']):
            target = self.state.link_target(filename, key)
            targets.append(target)
            for card_file, card_key in self.state.jump_locations(target):
                for line in refline_rows(self.state.jumps[card_file][card_key]):
                    if line not in rows:
                        rows.append(line)
            if not self.state.jump_locations(target) \
                    and target.casefold() in self.state.manifest_keys:
                rows.append(
                    f'<div class="refline"><span class="crossref">'
                    f'<span class="neutral">➔ </span>'
                    f'<a href="entry://{target}"><span class="refhwd">'
                    f'{escape(target)}</span></a></span></div>\n')
        return rows, targets

    # -- per-category handlers ----------------------------------------------
    def ensure_jump_card(self, action, changes):
        state = self.state
        filename = Path(action['target_file']).name
        exact = action['exact_key']
        tokens = anchor_tokens(action['anchor_or_target'])
        paired = [clean_paired(p) for p in action['paired_key'].split(';')
                  if clean_paired(p)]
        rows = []
        if tokens:
            rows = state.rows_for_anchors(tokens, action, prefer_keys=paired)
        else:
            ref = self.line_ref_card(action)
            anchor_text = action['anchor_or_target'].strip()
            if ref is not None:
                _fn, _key, ref_rows = ref
                # Prefer rows whose span text mentions the exact key; else all.
                matching = [r for r in ref_rows
                            if exact.casefold() in row_span_text(r).casefold()
                            or any(w in row_span_text(r).casefold()
                                   for w in exact.casefold().split()
                                   if len(w) > 3)]
                rows = matching or ref_rows
                tokens = [t for r in rows for t in row_anchors(r)]
                changes.append(f'resolved descriptive anchor via J reference '
                               f'to {_fn}:{_key} ({len(rows)} row(s))')
            elif anchor_text and '(' in anchor_text and \
                    state.jump_locations(anchor_text[anchor_text.index('(') + 1:
                                                     anchor_text.rindex(')')].strip()):
                source_key = anchor_text[anchor_text.index('(') + 1:
                                         anchor_text.rindex(')')].strip()
                for card_file, card_key in state.jump_locations(source_key):
                    rows.extend(refline_rows(state.jumps[card_file][card_key]))
                tokens = [t for r in rows for t in row_anchors(r)]
                changes.append(f'resolved descriptive anchor to source card '
                               f'{source_key!r} ({len(rows)} row(s))')
            elif anchor_text and state.jump_locations(anchor_text):
                # anchor_or_target names the retained source card.
                for card_file, card_key in state.jump_locations(anchor_text):
                    rows.extend(refline_rows(state.jumps[card_file][card_key]))
                tokens = [t for r in rows for t in row_anchors(r)]
            elif anchor_text.casefold() in state.manifest_keys:
                rows = [f'<div class="refline"><span class="crossref">'
                        f'<span class="neutral">➔ </span>'
                        f'<a href="entry://{anchor_text}"><span class="refhwd">'
                        f'{escape(anchor_text)}</span></a></span></div>\n']
            else:
                raise Drop(f'cannot resolve anchor/target {anchor_text!r}')
        if not rows:
            raise Drop('no refline rows resolved')
        # A new card must not StripKey-collide with a stock redirect:
        # drop this action instead of deleting the stock link later.
        if not state.jump_locations(exact):
            folded = lookup_key(exact)
            paired_cf = {clean_paired(x).casefold()
                         for x in action['paired_key'].split(';')}
            colliding = [(fn, k) for fn, records in state.links.items()
                         for k in records
                         if lookup_key(k) == folded
                         and k.casefold() != exact.casefold()
                         and k.casefold() not in paired_cf]
            if colliding:
                raise Drop(f'new card {exact!r} StripKey-collides with '
                           f'stock link {colliding}; card not created')
        # Upgrade same-key redirect: preserve its target rows, then
        # remove the redirect from every links file (cross-file).
        retained, _targets = self.retained_rows_from_link(action)
        merged = []
        for line in retained + rows:
            if line not in merged and row_identity(line) not in \
                    {row_identity(m) for m in merged}:
                merged.append(line)
        changed = self.add_card_rows(
            filename, exact, merged, action, changes,
            allow_same_anchor=action['category'] == 'add_sense_row')
        for link_file, link_key in state.link_locations(exact):
            self.delete_link(link_file, link_key, action, changes,
                             'same-key redirect upgraded to card')
            changed = True
        return changed, tokens

    def ensure_link(self, action, changes):
        state = self.state
        filename = Path(action['target_file']).name
        exact = action['exact_key']
        text = action['anchor_or_target']
        tokens = anchor_tokens(text)
        match = re.search(r'@@@LINK=(.+)$', text)
        target = match.group(1).strip() if match else ''
        if not target:
            # anchor_or_target may itself be the target key, or card=KEY.
            card_match = re.search(r'card=([^;]+)', text)
            if card_match:
                target = card_match.group(1).strip()
            elif text.strip() and (state.jump_locations(text.strip())
                                   or text.strip().casefold() in state.manifest_keys):
                target = text.strip()
            elif tokens:
                candidates = []
                for token in tokens:
                    for card_file, card in state.anchor_rows.get(token, []):
                        candidates.append(card)
                # Prefer a card whose key shares the exact key's words.
                def score(card):
                    words = set(exact.casefold().split())
                    return len(words & set(re.split(r'[\s/]+', card.casefold())))
                candidates = sorted(set(candidates), key=score, reverse=True)
                if candidates and score(candidates[0]) > 0:
                    target = candidates[0]
        if not target:
            raise Drop(f'cannot infer link target from {text!r}')
        if any(mark in target for mark in ('\n', '\r', '\t', '</>')):
            raise Drop(f'link target contains record-format injection: '
                       f'{target!r}')
        if target.casefold() == exact.casefold():
            raise Drop('link target equals exact key')
        # Existing same-key card blocks a redirect unless paired deletes it.
        paired = [clean_paired(p) for p in action['paired_key'].split(';')
                  if clean_paired(p)]
        if state.jump_locations(exact) and \
                exact.casefold() not in {p.casefold() for p in paired}:
            raise Drop(f'exact key {exact!r} already a jump card; '
                       f'redirect would conflict')
        folded = lookup_key(exact)
        occupied_by = [k for records_ in state.jumps.values() for k in records_
                       if lookup_key(k) == folded
                       and k.casefold() not in {p.casefold() for p in paired}]
        if occupied_by or (folded in state.manifest_folded
                           and target.casefold() not in state.manifest_keys):
            raise Drop(f'link key StripKey-collides with existing '
                       f'{occupied_by or ["manifest entry"]}; lookup already '
                       f'reaches it, redirect not created')
        records = state.links.setdefault(filename, {})
        existing = next((k for k in records if k.casefold() == exact.casefold()), None)
        changed = False
        if existing is not None:
            if state.link_target(filename, existing) != target:
                records[existing] = f'@@@LINK={target}\n'
                changes.append(f'retarget link {filename}:{existing} -> {target}')
                changed = True
        else:
            # Same key may live in another links file: move it
            # (cross-file delete, unlike pure_delete).
            for other_file, other_key in state.link_locations(exact):
                self.delete_link(other_file, other_key, action, changes,
                                 'moved to target links file')
                changed = True
            records[exact] = f'@@@LINK={target}\n'
            state.created_links[(filename, exact)] = action['action_id']
            changes.append(f'create link {filename}:{exact} -> {target}')
            changed = True
        return changed, tokens, target

    def handle_adjust_jump(self, action, changes):
        """adjust_target in jumps: label fix, link upgrade, preview fill, retarget.

        Edits every same-key card in all jumps files, not only
        target_file.  The notes-triggered edits below (draw attention,
        macaroni, geo labels, gloss fills) are one-off rules for the
        2026-12-12 list."""
        state = self.state
        filename = Path(action['target_file']).name
        exact = action['exact_key']
        notes = action['notes']
        tokens = anchor_tokens(action['anchor_or_target'])
        cards = [(fn, k) for fn, k in state.jump_locations(exact)]
        # Link upgrade (既有link升主卡): exact is a redirect, make it a card.
        if state.link_locations(exact) and not cards:
            changed, _ = self.ensure_jump_card(action, changes)
            return changed
        if not cards:
            raise Drop(f'adjust target card {exact!r} not found')
        changed = False
        for card_file, card_key in cards:
            body = state.jumps[card_file][card_key]
            new_body = body
            if 'stray' in notes or 'label' in action['paired_key'] \
                    or 'formatting' in notes or 'comma' in notes:
                new_body = fix_label(new_body, action)
            typo = re.search(r'parenthetical (\w+) to (\w+)', notes)
            if typo and typo.group(1) in new_body:
                new_body = new_body.replace(typo.group(1), typo.group(2))
            if '非反身' in notes and 'yourself' in new_body:
                new_body = new_body.replace(
                    'draw attention to yourself', 'draw attention to something')
            if 'macaroni' in exact and '/macaroni and cheese' in new_body:
                new_body = new_body.replace(
                    '<span class="collo">/macaroni and cheese',
                    '<span class="collo">macaroni and cheese')
            if new_body != body:
                state.jumps[card_file][card_key] = new_body
                changes.append(f'formatting fix in {card_file}:{card_key}')
                changed = True
                body = new_body
            # Preview/gloss fill or anchor retarget: replace the row for the
            # named anchor with the verbatim source row when it differs and
            # carries a definition the current row lacks (or a new anchor).
            if tokens:
                for token in tokens:
                    current = [r for r in refline_rows(body)
                               if token in row_anchors(r)]
                    source = state.source_row(token, action)
                    if source is None:
                        try:
                            source = state.synthesise_row(token, action)
                        except Drop:
                            source = None
                    if source is None:
                        continue
                    if not current:
                        # Retarget: card exists but points elsewhere (F2
                        # run round etc.) or preview row missing entirely.
                        if action['lane'] == 'early' or '改指' in notes \
                                or 'preview' in notes or 'gloss' in notes \
                                or '补' in notes or '填' in notes:
                            rows = [r for r in refline_rows(body)]
                            if action['lane'] == 'early':
                                rows = [source]
                            else:
                                rows.append(source)
                            state.jumps[card_file][card_key] = card_body(rows)
                            changes.append(
                                f'replace/add row {token} in {card_file}:{card_key}')
                            changed = True
                            body = state.jumps[card_file][card_key]
                    elif source not in current and \
                            ('class="def"' in source or 'class="gloss"' in source) and \
                            'class="def"' not in current[0] and \
                            'class="gloss"' not in current[0]:
                        body = body.replace(current[0], source, 1)
                        state.jumps[card_file][card_key] = body
                        changes.append(f'fill preview row {token} in '
                                       f'{card_file}:{card_key}')
                        changed = True
            # Wrong summary gloss: swap in the other body def named by notes.
            if tokens and 'correct summary gloss' in notes:
                body = state.jumps[card_file][card_key]
                rows = []
                for line in refline_rows(body):
                    line_tokens = set(row_anchors(line)) & set(tokens)
                    if line_tokens:
                        token = next(iter(line_tokens))
                        for candidate in state.body_defs(row_host(line), token):
                            text = re.sub(r'<[^>]+>', '', candidate).strip()
                            if text and text not in line and \
                                    any(w in notes for w in text.split()
                                        if len(w) > 4):
                                line = re.sub(r'<span class="def">.*?</span>',
                                              candidate, line, count=1, flags=re.S)
                                changed = True
                                changes.append(f'correct preview gloss {token} '
                                               f'in {card_file}:{card_key}')
                                break
                    rows.append(line)
                if changed:
                    state.jumps[card_file][card_key] = card_body(rows)
            # Blank/truncated preview: fill def from the body sense.
            if tokens and ('preview' in notes or 'gloss' in notes
                           or '补' in notes or '填' in notes or 'blank' in notes
                           or 'context cue' in notes):
                body = state.jumps[card_file][card_key]
                rows = []
                for line in refline_rows(body):
                    line_tokens = set(row_anchors(line)) & set(tokens)
                    if line_tokens:
                        def_match = re.search(r'<span class="def">(.*?)</span>',
                                              line, re.S)
                        def_text = (re.sub(r'<[^>]+>', '', def_match.group(1)).strip()
                                    if def_match else '')
                        truncated = def_text.endswith(
                            (' of', ' the', ' a', ' to', ' abbreviation of'))
                        if not def_text or truncated:
                            token = next(iter(line_tokens))
                            body_def = state.body_def(row_host(line), token)
                            if not body_def and 'context cue:' in notes:
                                cue = notes.split('context cue:', 1)[1].strip()
                                body_def = (f'<span class="def"> '
                                            f'{escape(cue)}</span>')
                            if body_def and body_def not in line:
                                if def_match:
                                    line = line[:def_match.start()] + body_def + \
                                        line[def_match.end():]
                                else:
                                    line = line.removesuffix('</div>\n') + \
                                        '<span class="neutral"> — </span>' + \
                                        body_def + '</div>\n'
                                changed = True
                                changes.append(
                                    f'fill preview def {token} from body in '
                                    f'{card_file}:{card_key}')
                    rows.append(line)
                if changed:
                    state.jumps[card_file][card_key] = card_body(rows)
            # Geo label additions (visit with / yield to).
            if 'American English label' in notes or 'US English label' in notes \
                    or 'US/American English label' in notes:
                body = state.jumps[card_file][card_key]
                rows = []
                for line in refline_rows(body):
                    if tokens and set(row_anchors(line)) & set(tokens) \
                            and 'class="geo"' not in line:
                        line = re.sub(r'(<span class="neutral"> at </span>)',
                                      r'<span class="geo"> American English</span>\1',
                                      line, count=1)
                        changed = True
                    rows.append(line)
                if changed:
                    state.jumps[card_file][card_key] = card_body(rows)
                    changes.append(f'add geo label in {card_file}:{card_key}')
        if not changed:
            raise Drop('adjust_target: no concrete edit resolved '
                       '(formatting/preview specification too vague or '
                       'already satisfied)')
        return changed

    def _snapshot(self):
        state = self.state
        return ({fn: dict(records) for fn, records in state.jumps.items()},
                {fn: dict(records) for fn, records in state.links.items()},
                dict(state.successor), dict(state.deleted_cause),
                dict(state.created_links), dict(state.created_cards),
                list(state.repairs), set(state.trimmed_cards))

    def _restore(self, snapshot):
        state = self.state
        (state.jumps, state.links, state.successor, state.deleted_cause,
         state.created_links, state.created_cards, state.repairs,
         state.trimmed_cards) = snapshot

    def run_action(self, action):
        state = self.state
        aid = action['action_id']
        if (aid, action['exact_key']) in SEMANTIC_DROPS:
            return {'status': 'dropped',
                    'reason': SEMANTIC_DROPS[(aid, action['exact_key'])],
                    'changes': []}
        category = action['category']
        target_is_jump = 'entries-jumps' in action['target_file']
        exact = action['exact_key']
        tokens = anchor_tokens(action['anchor_or_target'])
        paired = [clean_paired(p) for p in action['paired_key'].split(';')
                  if clean_paired(p)]
        changes = []
        snapshot = self._snapshot()
        if category in ('pure_add', 'atomic_rekey', 'add_sense_row') and \
                ('…' in exact or '...' in exact or '(' in exact or ')' in exact) and \
                not state.jump_locations(exact) and not state.link_locations(exact):
            return {'status': 'dropped',
                    'reason': 'new key contains parenthesis/ellipsis '
                              '(features hard rule); old key retained',
                    'changes': []}
        try:
            if category == 'pure_delete':
                changed = self.do_pure_delete(action, changes)
            elif category == 'adjust_target' and target_is_jump:
                changed = self.handle_adjust_jump(action, changes)
            elif category == 'adjust_target':
                changed, _t, _target = self.ensure_link(action, changes)
                if not changed:
                    raise Drop('link already points at the specified target')
            elif DELETE_SIDE_RE.search(action['notes']) and category == 'atomic_rekey':
                # Bundle delete side: remove the exact old key, add nothing.
                # Paired only annotates the surviving card (e.g.
                # 'fierce competition (s2 row)') and must NEVER be deleted
                # as a fallback: if the exact old key is already gone
                # (second run, companion action), this action is
                # noop/dropped and the paired survivor stays.
                if not (state.link_locations(exact)
                        or state.jump_locations(exact)):
                    raise Drop(f'delete-side exact old key {exact!r} not '
                               f'found; paired key preserved')
                outcome = self.delete_old_key(exact, tokens, action, changes)
                changed = outcome in ('deleted', 'already')
                if not changed:
                    raise Drop('delete-side old key not found')
            elif target_is_jump:
                changed, tokens = self.ensure_jump_card(action, changes)
                if category == 'atomic_rekey':
                    protect = set()
                    match = re.search(r'@@@LINK=(.+)$', action['anchor_or_target'])
                    if match:
                        protect.add(match.group(1).strip().casefold())
                    for old in paired:
                        if old.casefold() == exact.casefold():
                            # Same-key migration already handled (link removed
                            # in ensure); a notes-named old row may still go.
                            self.delete_named_old_row(action, changes)
                            continue
                        outcome = self.delete_old_key(
                            old, tokens, action, changes, protect_cf=protect)
                        if outcome == 'deleted':
                            state.successor[old.casefold()] = exact
                            changed = True
                elif category == 'add_sense_row':
                    for old in paired:
                        if old.casefold() != exact.casefold() and \
                                re.search(r'atomic delete of ' + re.escape(old),
                                          action['notes'], re.I):
                            self.delete_old_key(old, tokens, action, changes)
                            changed = True
            else:  # links target: pure_add / atomic_rekey
                changed, tokens, target = self.ensure_link(action, changes)
                if category == 'atomic_rekey':
                    protect = {target.casefold()}
                    for old in paired:
                        if old.casefold() == exact.casefold():
                            continue
                        outcome = self.delete_old_key(
                            old, tokens, action, changes, protect_cf=protect)
                        if outcome == 'deleted':
                            state.successor[old.casefold()] = exact
                            changed = True
            if not changed:
                self._restore(snapshot)
                return {'status': 'noop', 'reason': 'post-state already satisfied',
                        'changes': changes}
            return {'status': 'executed', 'reason': '', 'changes': changes}
        except Drop as exc:
            self._restore(snapshot)
            if exact.casefold() in state.deleted_cause and 'not found' in str(exc):
                return {'status': 'noop',
                        'reason': 'already deleted by a companion action '
                                  f"({state.deleted_cause[exact.casefold()]})",
                        'changes': changes}
            return {'status': 'dropped', 'reason': str(exc), 'changes': changes}
        except Exception as exc:  # unexpected: fatal for this action only
            self._restore(snapshot)
            return {'status': 'fatal',
                    'reason': f'unexpected {type(exc).__name__}: {exc}',
                    'changes': changes}

    def delete_named_old_row(self, action, changes):
        """Same-key换行: notes name an old anchor row to remove."""
        notes = action['notes']
        match = re.search(r'删[^，。;]*?([A-Za-z][\w]*_s\d+)\s*行', notes) or \
            re.search(r'delete[^.;]*?([A-Za-z][\w]*_s\d+)\s*row', notes, re.I)
        if not match:
            return
        old_token = match.group(1)
        if old_token in anchor_tokens(action['anchor_or_target']):
            return
        filename = Path(action['target_file']).name
        records = self.state.jumps.get(filename, {})
        key = next((k for k in records
                    if k.casefold() == action['exact_key'].casefold()), None)
        if key is None:
            return
        rows = refline_rows(records[key])
        keep = [r for r in rows if old_token not in row_anchors(r)]
        if keep and len(keep) < len(rows):
            records[key] = card_body(keep)
            changes.append(f'remove old row {old_token} from {filename}:{key}')

    def do_pure_delete(self, action, changes):
        """Delete only inside the action's target_file.

        Same-key cards/links in other files are other senses and survive
        (e.g. chip in: delete the lookup_collisions card, keep the F5
        noun card)."""
        state = self.state
        exact = action['exact_key']
        tokens = anchor_tokens(action['anchor_or_target'])
        target_file = Path(action['target_file']).name
        notes = action['notes'] + ' ' + action['anchor_or_target'] + ' ' + \
            action.get('preserve_notes', '')
        row_only = bool(ROW_ONLY_RE.search(notes))
        if 'entries-jumps' in action['target_file']:
            records = state.jumps.get(target_file, {})
            key = next((k for k in records
                        if k.casefold() == exact.casefold()), None)
            if key is None:
                raise Drop(f'delete card {exact!r} not found in {target_file}')
            # 只撤/只去…卡 means remove that (duplicate) card in the target
            # file; 只删/只去…行 means row-only.  卡空可移除 allows the
            # target-file card to vanish when its only row goes.
            if re.search(r'只(撤|去|删)[^，。;|,]{0,12}卡', action['notes']) and \
                    not re.search(r'只(撤|去|删)[^，。;|,]{0,12}行', action['notes']):
                row_only = False
            whole = bool(re.search(r'整卡|整键|删.*卡|截短卡|冲突卡|delete the card|'
                                   r'卡空可移除|整卡消失',
                                   action['notes'])) and not row_only
            if re.search(r'卡空可移除|整卡消失', action['notes']):
                whole, row_only = True, False
            result = self.delete_card_or_rows(
                target_file, key, tokens, action, changes,
                whole=whole, row_only=row_only)
            if result == 'kept':
                raise Drop(f'no deletable row in {target_file}:{key} '
                           f'(card kept)')
            return True
        records = state.links.get(target_file, {})
        key = next((k for k in records if k.casefold() == exact.casefold()), None)
        if key is None:
            raise Drop(f'delete link {exact!r} not found in {target_file}')
        self.delete_link(target_file, key, action, changes, 'pure_delete')
        return True

    # -- phases + post repairs ----------------------------------------------
    def run(self):
        def phase(action):
            cat, jump = action['category'], 'entries-jumps' in action['target_file']
            order = {
                ('adjust_target', True): 0,
                ('pure_add', True): 1,
                ('add_sense_row', True): 2,
                ('atomic_rekey', True): 3,
                ('pure_delete', True): 4,
                ('pure_add', False): 5,
                ('atomic_rekey', False): 6,
                ('adjust_target', False): 7,
                ('pure_delete', False): 8,
                ('add_sense_row', False): 9,
            }
            return order.get((cat, jump), 9)

        for action in sorted(self.actions, key=phase):
            self.results[action['action_id']] = self.run_action(action)
        self.repair_post_state()
        return self.results

    def repair_post_state(self):
        state = self.state
        for _ in range(10):
            jump_cf = state.jump_key_set()
            normal_cf = state.manifest_keys | jump_cf
            occupied = {}
            for key_cf in normal_cf:
                occupied.setdefault(lookup_key(key_cf), ('normal', key_cf))
            problems = []
            for filename, records in state.links.items():
                for key, body in list(records.items()):
                    target = body.removeprefix('@@@LINK=').strip()
                    folded = lookup_key(key)
                    if target.casefold() not in normal_cf:
                        problems.append(('dead', filename, key, target))
                    elif not folded or folded in occupied:
                        problems.append(('collision', filename, key, target))
                    else:
                        occupied[folded] = ('link', key)
            if not problems:
                return
            for kind, filename, key, target in problems:
                if key not in state.links.get(filename, {}):
                    continue
                created_by = state.created_links.get((filename, key))
                # Stock links are never deleted by repair: only links this
                # batch created, or inbound links whose target this batch
                # deleted, are repaired.  Other problems are left for
                # post_checks to report as fatal.
                if not created_by and target.casefold() not in \
                        state.deleted_cause:
                    continue
                if kind == 'dead':
                    successor = state.successor.get(target.casefold())
                    if successor and successor.casefold() in normal_cf \
                            and successor.casefold() != key.casefold():
                        state.links[filename][key] = f'@@@LINK={successor}\n'
                        state.repairs.append(
                            {'kind': 'inbound_repoint', 'file': filename,
                             'key': key, 'from': target, 'to': successor,
                             'cause': state.deleted_cause.get(target.casefold())})
                        continue
                    del state.links[filename][key]
                    state.repairs.append(
                        {'kind': 'inbound_co_delete', 'file': filename,
                         'key': key, 'from': target,
                         'cause': state.deleted_cause.get(target.casefold())})
                    if created_by and created_by in self.results and \
                            self.results[created_by]['status'] == 'executed':
                        self.results[created_by] = {
                            'status': 'dropped',
                            'reason': f'created link target {target!r} does not '
                                      f'exist in post-state; link removed',
                            'changes': self.results[created_by]['changes']}
                else:  # StripKey collision
                    del state.links[filename][key]
                    state.repairs.append(
                        {'kind': 'collision_link_removed', 'file': filename,
                         'key': key, 'from': target,
                         'cause': 'StripKey collision with card/manifest/link'})
                    if created_by and created_by in self.results and \
                            self.results[created_by]['status'] == 'executed':
                        self.results[created_by] = {
                            'status': 'dropped',
                            'reason': 'created link StripKey-collides with an '
                                      'existing card/manifest/link; removed',
                            'changes': self.results[created_by]['changes']}


def fix_label(body, action):
    """Remove stray ')' / ',' in geo/register labels of the named card."""
    out, pos = [], 0
    for match in re.finditer(r'<span class="(?:geo|registerlab)">', body):
        if match.start() < pos:
            continue
        span = extract_span(body, match.start())
        inner = re.sub(r'<[^>]+>', '', span)
        # Stray paren wrapped in a neutral span inside the label only;
        # gloss parentheses elsewhere in the row must survive.
        fixed = span.replace('<span class="neutral">)</span>', '')
        fixed = fixed.replace('<span class="neutral">(</span>', '(')
        if inner.strip().startswith(')'):
            fixed = re.sub(r'(<span class="(?:geo|registerlab)">\s*)\)', r'\1',
                           fixed, count=1)
        if span.count(')') > span.count('(') and span.endswith(')</span>'):
            fixed = fixed[:-len(')</span>')] + '</span>'
        if inner.rstrip().endswith(',') and 'English' in inner:
            fixed = fixed.replace(',</span>', '</span>')
        out.append(body[pos:match.start()])
        out.append(fixed)
        pos = match.start() + len(span)
    out.append(body[pos:])
    return ''.join(out)


def post_checks(state, baseline_slash_links):
    jump_cf = state.jump_key_set()
    normal_cf = state.manifest_keys | jump_cf
    dead, collisions = [], []
    occupied = {lookup_key(k) for k in normal_cf}
    slash_links, paren_keys = [], []
    for filename, records in state.links.items():
        for key, body in records.items():
            target = body.removeprefix('@@@LINK=').strip()
            if target.casefold() not in normal_cf:
                dead.append(f'{filename}:{key} -> {target}')
            folded = lookup_key(key)
            if not folded or folded in occupied:
                collisions.append(f'{filename}:{key}')
            occupied.add(folded)
            if '/' in key:
                slash_links.append(key)
            if '(' in key or ')' in key or '...' in key or '…' in key:
                paren_keys.append(key)
    for records in state.jumps.values():
        for key in records:
            if '(' in key or ')' in key or '...' in key or '…' in key:
                paren_keys.append(key)
    sort_violations = []
    for folder, files in (('jumps', state.jumps), ('links', state.links)):
        for filename, records in files.items():
            folded = [k.casefold() for k in records]
            if len(set(folded)) != len(folded):
                sort_violations.append(f'{folder}/{filename}: casefold dup')
            encoded = encode_records(records).decode('utf-8')
            written = [r.split('\n', 1)[0]
                       for r in encoded.split('</>\n') if r]
            if [k.casefold() for k in written] != sorted(folded):
                sort_violations.append(f'{folder}/{filename}: order')
    return {
        'dead_links': dead,
        'stripkey_collisions': collisions,
        'slash_link_keys': sorted(slash_links),
        'new_slash_link_keys': sorted(set(slash_links) - baseline_slash_links),
        'paren_ellipsis_keys': sorted(paren_keys),
        'sort_violations': sort_violations,
        'jump_cards': sum(len(r) for r in state.jumps.values()),
        'links': sum(len(r) for r in state.links.values()),
    }


FATAL_CHECK_KEYS = ('dead_links', 'stripkey_collisions',
                    'new_slash_link_keys', 'paren_ellipsis_keys',
                    'sort_violations')


def _empty_checks(state):
    return {'dead_links': [], 'stripkey_collisions': [],
            'slash_link_keys': [], 'new_slash_link_keys': [],
            'paren_ellipsis_keys': [], 'sort_violations': [],
            'jump_cards': sum(len(r) for r in state.jumps.values()),
            'links': sum(len(r) for r in state.links.values())}


def plan(project, actions_path):
    """Simulate the action list; return (outputs, report), writing nothing.

    ``outputs`` maps path -> new bytes for files whose parsed records
    actually changed (format-only differences are never output).  When
    any fatal check, fatal action or batch-level error is present,
    ``outputs`` is empty so a caller cannot apply a partial/unsafe
    state; ``report['would_change_files']`` still lists what the
    simulation would have changed.  Malformed input (unknown category
    or target file, duplicate action_id, truncated records, key-field
    injection) raises ValueError before any simulation."""
    state = State(project)
    baseline_slash = {k for records in state.links.values()
                      for k in records if '/' in k}
    with open(actions_path, encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        required = {'action_id', 'category', 'target_file', 'exact_key',
                    'anchor_or_target', 'paired_key', 'notes'}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f'action list missing columns: {sorted(missing)}')
        actions = list(reader)
    seen_ids = set()
    for action in actions:
        aid = action['action_id']
        if aid in seen_ids:
            raise ValueError(f'duplicate action_id: {aid}')
        seen_ids.add(aid)
        if action['category'] not in CATEGORIES:
            raise ValueError(f"{aid}: unknown category "
                             f"{action['category']!r}")
        target = action['target_file']
        name = Path(target).name
        if 'entries-jumps' in target and name not in JUMP_FILES:
            raise ValueError(f'{aid}: target_file not a known jumps file: '
                             f'{target}')
        if 'entries-links' in target and name not in LINK_FILES:
            raise ValueError(f'{aid}: target_file not a known links file: '
                             f'{target}')
        if 'entries-jumps' not in target and 'entries-links' not in target:
            raise ValueError(f'{aid}: target_file outside jumps/links: '
                             f'{target}')
        exact = action['exact_key']
        if not exact or exact != exact.strip():
            raise ValueError(f'{aid}: exact_key empty or padded: {exact!r}')
        validate_key_text(exact, aid, 'exact_key')
        for column in ('anchor_or_target', 'paired_key', 'notes',
                       'preserve_notes', 'lane'):
            action.setdefault(column, '')
            if action[column] is None:
                action[column] = ''
        validate_key_text(action['paired_key'], aid, 'paired_key')
        for part in action['paired_key'].split(';'):
            cleaned = clean_paired(part)
            if cleaned:
                validate_key_text(cleaned, aid, 'paired_key')
        # anchor_or_target carries key material (@@@LINK= target, card=
        # target, source-card name): no record-format injection there.
        anchor_text = action['anchor_or_target']
        if any(mark in anchor_text for mark in ('\n', '\r', '\t', '</>')):
            raise ValueError(f'{aid}: anchor_or_target contains a newline, '
                             f'tab or </> (record-format injection): '
                             f'{anchor_text!r}')
        for pattern in (r'@@@LINK=(.+)$', r'card=([^;]+)'):
            match = re.search(pattern, anchor_text)
            if match:
                validate_key_text(match.group(1).strip(), aid,
                                  'anchor_or_target target')
    results, checks, outputs, fatal_error = {}, None, {}, ''
    try:
        executor = Executor(state, actions)
        results = executor.run()
        checks = post_checks(state, baseline_slash)
        for folder, files, originals in (
                ('entries-jumps', state.jumps, state.original_jumps),
                ('entries-links', state.links, state.original_links)):
            for filename, records in files.items():
                if records == originals.get(filename, {}):
                    continue  # untouched or format-only difference
                path = state.project / folder / filename
                data = encode_records(records)
                if not path.is_file() or path.read_bytes() != data:
                    outputs[path] = data
    except Exception as exc:  # batch-level failure: report, write nothing
        fatal_error = f'unexpected {type(exc).__name__}: {exc}'
        checks = _empty_checks(state)
        outputs = {}
    would_change = sorted(str(p) for p in outputs)
    by_category = collections.Counter()
    dropped, fatal_actions, full_results = [], [], {}
    for action in actions:
        result = results.get(action['action_id']) or {
            'status': 'fatal',
            'reason': fatal_error or 'action did not run',
            'changes': []}
        full_results[action['action_id']] = result
        by_category[(action['category'], result['status'])] += 1
        if result['status'] == 'fatal':
            fatal_actions.append({'action_id': action['action_id'],
                                  'category': action['category'],
                                  'exact_key': action['exact_key'],
                                  'reason': result['reason']})
        if result['status'] != 'executed':
            dropped.append({'action_id': action['action_id'],
                            'category': action['category'],
                            'exact_key': action['exact_key'],
                            'status': result['status'],
                            'reason': result['reason']})
    fatal = bool(fatal_error or fatal_actions
                 or any(checks[key] for key in FATAL_CHECK_KEYS))
    if fatal:
        outputs = {}
    report = {
        'actions_total': len(actions),
        'by_category_status': {f'{c}/{s}': n
                               for (c, s), n in sorted(by_category.items())},
        'executed': sum(n for (_c, s), n in by_category.items()
                        if s == 'executed'),
        'dropped_or_noop': dropped,
        'fatal_actions': fatal_actions,
        'fatal_error': fatal_error,
        'repairs': state.repairs,
        'checks': checks,
        'changed_files': sorted(str(p) for p in outputs),
        'would_change_files': would_change,
        'results': full_results,
    }
    return outputs, report


def _stage_bytes(path, data):
    """Write ``data`` to a temp file beside ``path``; return its path.

    The temp file is fsynced and given the original file's mode (or
    0644 for a new file) so the later rename is a clean atomic swap."""
    mode = 0o644
    if path.exists() and not path.is_symlink():
        mode = stat.S_IMODE(path.stat().st_mode)
    fd, temp = tempfile.mkstemp(dir=path.parent,
                                prefix=f'.{path.name}.', suffix='.tmp')
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temp, mode)
    except BaseException:
        Path(temp).unlink(missing_ok=True)
        raise
    return Path(temp)


def _fsync_dir(path):
    try:
        fd = os.open(path, os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(fd)
    except OSError:
        pass
    finally:
        os.close(fd)


def write_outputs_atomic(outputs):
    """Replace every file in ``outputs`` (path -> bytes) all-or-nothing.

    Every new file is staged to a temp file in its target directory and
    every original is backed up (hard link / symlink target) *before*
    the first rename.  If staging, backup or any rename fails, files
    already replaced are rolled back from their backups and the error
    propagates: no mixed old/new state is left behind.  A rename
    replaces a symlink itself rather than writing through it."""
    staged = []    # [path, temp-or-None]
    backups = {}   # path -> ('file', backup_path) | ('symlink', target)
    #              | ('missing', None)
    replaced = []
    try:
        for path, data in outputs.items():
            staged.append([path, _stage_bytes(path, data)])
        for path, _temp in staged:
            if path.is_symlink():
                backups[path] = ('symlink', os.readlink(path))
            elif path.exists():
                fd, backup = tempfile.mkstemp(
                    dir=path.parent, prefix=f'.{path.name}.',
                    suffix='.bak')
                os.close(fd)
                Path(backup).unlink()
                try:
                    os.link(path, backup)
                except BaseException:
                    Path(backup).unlink(missing_ok=True)
                    raise
                backups[path] = ('file', Path(backup))
            else:
                backups[path] = ('missing', None)
        for entry in staged:
            path, temp = entry
            os.replace(temp, path)
            entry[1] = None
            replaced.append(path)
    except BaseException as exc:
        rollback_errors = []
        for path in reversed(replaced):
            kind, backup = backups[path]
            try:
                if kind == 'file':
                    os.replace(backup, path)
                    backups[path] = ('missing', None)
                elif kind == 'symlink':
                    path.unlink(missing_ok=True)
                    os.symlink(backup, path)
                else:
                    path.unlink(missing_ok=True)
            except OSError as rollback_exc:
                rollback_errors.append(f'{path}: {rollback_exc}')
        if rollback_errors:
            raise RuntimeError(
                'write failed and rollback was incomplete; mixed state '
                f'possible for: {rollback_errors}') from exc
        raise
    finally:
        for _path, temp in staged:
            if temp is not None:
                temp.unlink(missing_ok=True)
        for kind, backup in backups.values():
            if kind == 'file':
                backup.unlink(missing_ok=True)
        for parent in {path.parent for path, _temp in staged}:
            _fsync_dir(parent)


def _report_bytes(report):
    return (json.dumps(report, ensure_ascii=False, indent=2) + '\n'
            ).encode('utf-8')


def _write_report(path, report):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = _stage_bytes(path, _report_bytes(report))
    try:
        os.replace(temp, path)
    except BaseException:
        temp.unlink(missing_ok=True)
        raise
    _fsync_dir(path.parent)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path('dictionary'))
    parser.add_argument('--actions', type=Path, required=True,
                        help='external action-list TSV (not kept in the repo)')
    parser.add_argument('--report', type=Path, required=True)
    parser.add_argument('--apply', action='store_true',
                        help='write changed TXT files (default: dry run)')
    args = parser.parse_args()
    try:
        outputs, report = plan(args.project, args.actions)
    except Exception as exc:  # malformed input etc.: still leave a report
        report = {'fatal_error': f'{type(exc).__name__}: {exc}',
                  'applied': False}
        try:
            _write_report(args.report, report)
        except Exception as report_exc:
            print(json.dumps({'fatal_error': report['fatal_error'],
                              'report_error': str(report_exc),
                              'applied': False}, ensure_ascii=False))
            return 1
        print(json.dumps({'fatal_error': report['fatal_error'],
                          'applied': False}, ensure_ascii=False))
        return 1
    checks = report['checks']
    fatal = bool(report['fatal_error'] or report['fatal_actions']
                 or any(checks[key] for key in FATAL_CHECK_KEYS))
    if fatal:
        report['applied'] = False
        try:
            _write_report(args.report, report)
        except Exception as report_exc:
            print(json.dumps({'report_error': str(report_exc),
                              'applied': False}, ensure_ascii=False))
            return 1
        print(json.dumps(
            {'fatal_checks': {key: checks[key] for key in FATAL_CHECK_KEYS},
             'fatal_actions': report['fatal_actions'],
             'fatal_error': report['fatal_error'],
             'applied': False}, ensure_ascii=False))
        return 1
    if not args.apply:
        report['applied'] = False
        try:
            _write_report(args.report, report)
        except Exception as report_exc:
            print(json.dumps({'report_error': str(report_exc),
                              'applied': False}, ensure_ascii=False))
            return 1
        print(json.dumps({'executed': report['executed'],
                          'dropped_or_noop': len(report['dropped_or_noop']),
                          'repairs': len(report['repairs']),
                          'changed_files': len(outputs),
                          'applied': False}, ensure_ascii=False))
        return 0
    # Stage the report first (proves the report path is writable), write
    # the data files, then rename the report into place last.
    report['applied'] = True
    staged_report = None
    try:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        staged_report = _stage_bytes(args.report, _report_bytes(report))
        write_outputs_atomic(outputs)
    except Exception as exc:
        if staged_report is not None:
            staged_report.unlink(missing_ok=True)
        report['applied'] = False
        report['write_error'] = f'{type(exc).__name__}: {exc}'
        try:
            _write_report(args.report, report)
        except Exception as report_exc:
            print(json.dumps({'write_error': report['write_error'],
                              'report_error': str(report_exc),
                              'applied': False}, ensure_ascii=False))
            return 1
        print(json.dumps({'write_error': report['write_error'],
                          'applied': False}, ensure_ascii=False))
        return 1
    try:
        os.replace(staged_report, args.report)
        _fsync_dir(args.report.parent)
    except Exception as exc:
        staged_report.unlink(missing_ok=True)
        print(json.dumps({'report_error': f'{type(exc).__name__}: {exc}',
                          'applied': True}, ensure_ascii=False))
        return 1
    print(json.dumps({'executed': report['executed'],
                      'dropped_or_noop': len(report['dropped_or_noop']),
                      'repairs': len(report['repairs']),
                      'changed_files': len(outputs),
                      'applied': True}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
