"""Structural coverage of index rows by a Feature 2 phrasal-verb card."""
from collections import defaultdict
import json
import re

from lookup_keys import auxiliary_records


_LINK = re.compile(r'<a href="entry://([^"#]+)#([^"]+)">')
_ANCHOR = re.compile(r'<a name="([^"]+)"></a>')
_PHRVB = '<span class="phrvbentry">'


def extract_span_at(text, idx):
    """Extract a balanced <span ...>...</span> starting at idx."""
    gt = text.find('>', idx)
    if gt == -1:
        return None, idx
    depth = 1
    i = gt + 1
    n = len(text)
    while i < n and depth > 0:
        if text[i:i + 6] == '<span ' or text[i:i + 5] == '<span>':
            depth += 1
            i += 5
        elif text[i:i + 7] == '</span>':
            depth -= 1
            if depth == 0:
                return text[idx:i + 7], i + 7
            i += 7
        else:
            i += 1
    return None, idx



class PhrasalCoverage:
    def __init__(self, project, manifest=None):
        self.heads = defaultdict(set)
        self.wanted = defaultdict(set)
        self.shards = defaultdict(set)
        self.cache = {}
        path = project / 'entries-jumps' / 'phrasal_verbs.txt'
        if not path.is_file():
            return
        for key, body in auxiliary_records(path):
            for line in body.splitlines():
                if not line.startswith('<div class="refline">') or 'class="phrvbhwd"' not in line:
                    continue
                match = _LINK.search(line)
                if match:
                    host, head = match.groups()
                    self.heads[key.casefold(), host].add(head)
                    self.wanted[host].add(head)
        if not self.heads:
            return
        if manifest is None:
            manifest = json.loads((project / 'manifest.json').read_text(encoding='utf-8'))
        for chunk in manifest['chunks']:
            for record in chunk['records']:
                host = record['key']
                if host in self.wanted:
                    self.shards[host].add(project / chunk['file'])

    def _read_shard(self, path):
        found = defaultdict(list)
        for record in path.read_text(encoding='utf-8').split('</>\n'):
            host, _, body = record.partition('\n')
            if host not in self.wanted or _PHRVB not in body:
                continue
            body = body.replace('\n', '')
            cursor = 0
            while (start := body.find(_PHRVB, cursor)) >= 0:
                block, end = extract_span_at(body, start)
                cursor = end if block else start + len(_PHRVB)
                if not block:
                    continue
                anchors = _ANCHOR.findall(block)
                if anchors and anchors[0] in self.wanted[host]:
                    found[host, anchors[0]].append(frozenset(anchors))
        return found

    def covers(self, key, host, anchor):
        if not anchor:
            return False
        for head in self.heads.get((key.casefold(), host), ()):
            blocks = []
            for path in self.shards.get(host, ()):
                if path not in self.cache:
                    self.cache[path] = self._read_shard(path)
                blocks.extend(self.cache[path].get((host, head), ()))
            if len(blocks) == 1 and anchor in blocks[0]:
                return True
        return False

    def covers_line(self, key, line):
        if not line.startswith('<div class="refline">'):
            return False
        match = _LINK.search(line)
        return bool(match and self.covers(key, *match.groups()))


def drop_newly_covered_rows(jumps, before, coverage):
    """Guard rows added or moved by alias repair; preserve legacy rows verbatim."""
    for name, cards in jumps.items():
        if name == 'phrasal_verbs.txt':
            continue
        for key, body in list(cards.items()):
            old_lines = set(before.get(name, {}).get(key, '').splitlines(keepends=True))
            kept = [line for line in body.splitlines(keepends=True)
                    if line in old_lines or not coverage.covers_line(key, line)]
            updated = ''.join(kept)
            if updated == body:
                continue
            if any(line.startswith('<div class="refline">') for line in kept):
                cards[key] = updated
            else:
                del cards[key]
