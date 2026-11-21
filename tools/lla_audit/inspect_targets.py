from pathlib import Path
import re
from collections import defaultdict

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

# One pass
results = defaultdict(lambda: {'count': 0, 'shards': set(), 'lines': []})

for p in shards:
    content = p.read_text(encoding='utf-8')
    for old, new in targets:
        if old in content:
            c = content.count(old)
            results[old]['count'] += c
            results[old]['shards'].add(p.name)

for old, new in targets:
    res = results[old]
    print(f"Target: {old!r} -> {new!r}")
    print(f"  Count: {res['count']} across {len(res['shards'])} shards")

# Also check LLA
lla_path = ROOT / 'dictionary/lla/extracted_lla.txt'
lla_content = lla_path.read_text(encoding='utf-8')
print("\nIn LLA:")
for old, new in targets:
    c = lla_content.count(old)
    if c:
        print(f"  {old!r}: {c}")
