from pathlib import Path
import re
import json

ROOT = Path('.')
shards = sorted((ROOT / 'dictionary/entries').glob('part-*.txt'))

targets = [
    ('in fact .', 'in fact.'),
    ('back of his head .', 'back of his head.'),
    ('by telephone . Telephone', 'by telephone. Telephone'),
    ('other liquids . This', 'other liquids. This'),
    ('messy divorce .', 'messy divorce.'),
    ('world development .', 'world development.'),
    ('protective headgear .', 'protective headgear.'),
    ('perfectly possible .', 'perfectly possible.'),
    ('this scene was cut .', 'this scene was cut.'),
    ('"RoboCop" .', '"RoboCop".'),
    ('conductor</span></span> . He', 'conductor</span></span>. He')
]

records_found = []

for p in shards:
    lines = p.read_text(encoding='utf-8').splitlines()
    curr_key = None
    curr_id = None
    for idx, line in enumerate(lines, 1):
        if line.startswith('# '):
            curr_key = line[2:].strip()
        elif line.startswith('id: '):
            curr_id = line[4:].strip()
        for old, new in targets:
            if old in line:
                records_found.append({
                    'target': old,
                    'key': curr_key,
                    'id': curr_id,
                    'shard': p.name,
                    'line': idx
                })

print(f"Total matching locations: {len(records_found)}")
by_key = {}
for r in records_found:
    by_key.setdefault(r['target'], set()).add(r['key'])

for t, keys in by_key.items():
    print(f"\nTarget {t!r} ({len(keys)} keys):")
    print(f"  {sorted(keys)}")

Path('build').mkdir(exist_ok=True)
with open('build/records_to_fix.json', 'w', encoding='utf-8') as f:
    json.dump(records_found, f, indent=2, ensure_ascii=False)
