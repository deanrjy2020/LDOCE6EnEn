"""Process-local fixtures for tests that never modify their dictionary source."""
from collections import OrderedDict
from functools import lru_cache
from pathlib import Path

from dictionary_tools import _load_manifest


@lru_cache(maxsize=1)
def shard_texts(entries_dir):
    """Share the decoded corpus across read-only tests that scan every shard."""
    return {path.name: path.read_text(encoding='utf-8')
            for path in sorted(entries_dir.glob('part-*.txt'))}


@lru_cache(maxsize=1)
def source_for(project):
    """Share the read-only fixture across content test modules in this process."""
    return ContentSource(project)


class ContentSource:
    """Read a fixed source snapshot. Create a new instance after any source edit."""

    def __init__(self, project):
        self.project = Path(project)
        self.files = {}
        manifest = _load_manifest(self.project)
        for chunk in manifest['chunks']:
            for record in chunk['records']:
                key = record['key'].lstrip('\ufeff').casefold()
                self.files.setdefault(key, set()).add(chunk['file'])
        self.shards = OrderedDict()
        self.results = {}

    def _shard(self, name):
        if name in self.shards:
            self.shards.move_to_end(name)
            return self.shards[name]
        lines = (self.project / name).read_text(encoding='utf-8').split('\n')
        records = {}
        index = 0
        while index < len(lines):
            key = lines[index].lstrip('\ufeff').casefold()
            index += 1
            body = []
            while index < len(lines) and lines[index] != '</>':
                body.append(lines[index])
                index += 1
            index += 1
            records.setdefault(key, []).append('\n'.join(body))
        self.shards[name] = records
        # Keep only a small working set of whole shards, plus queried bodies.
        if len(self.shards) > 16:
            self.shards.popitem(last=False)
        return records

    def bodies(self, key):
        key = key.casefold()
        if key not in self.results:
            self.results[key] = tuple(
                body
                for name in sorted(self.files.get(key, ()))
                for body in self._shard(name).get(key, ())
            )
        return list(self.results[key])
