"""Scan all 565 shards in dictionary/entries/ for apostrophe spacing anomalies
such as 'He\' s' and 'that \'d'
"""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
ENTRIES_DIR = ROOT / "dictionary" / "entries"

re_post_apo_space = re.compile(r"\b([A-Za-z]+)'\s+(s|t|d|m|ll|re|ve)\b")
re_pre_apo_space = re.compile(r"\b([A-Za-z]+)\s+'(s|t|d|m|ll|re|ve)\b")
re_oclock = re.compile(r"\bo'\s+clock\b", re.IGNORECASE)

matches_post = []
matches_pre = []
matches_oclock = []

for p in sorted(ENTRIES_DIR.glob("part-*.txt")):
    text = p.read_text(encoding="utf-8")

    # 1. Post apostrophe space: e.g. He' s
    for m in re_post_apo_space.finditer(text):
        snippet = text[max(0, m.start()-40):min(len(text), m.end()+40)].replace("\n", " ")
        matches_post.append({
            "shard": p.name,
            "match": m.group(0),
            "snippet": snippet
        })

    # 2. Pre apostrophe space: e.g. that 'd
    for m in re_pre_apo_space.finditer(text):
        # Exclude quoted single letters like 's' or 'd' (e.g. takes 's' in plural)
        # Check if following character is another quote
        end = m.end()
        if end < len(text) and text[end] == "'":
            continue
        w1 = m.group(1).lower()
        if w1 in ("and", "take", "takes", "taking", "writes", "writing", "say", "letter", "sound"):
            continue
        snippet = text[max(0, m.start()-40):min(len(text), m.end()+40)].replace("\n", " ")
        matches_pre.append({
            "shard": p.name,
            "match": m.group(0),
            "snippet": snippet
        })

    # 3. o' clock
    for m in re_oclock.finditer(text):
        snippet = text[max(0, m.start()-40):min(len(text), m.end()+40)].replace("\n", " ")
        matches_oclock.append({
            "shard": p.name,
            "match": m.group(0),
            "snippet": snippet
        })

print(f"=== Results across all 565 shards ===")
print(f"1. Post-apostrophe space (e.g. He' s): {len(matches_post)}")
for item in matches_post:
    print(f"   [{item['shard']}] '{item['match']}' in: {item['snippet']}")

print(f"\n2. Pre-apostrophe space (e.g. that 'd): {len(matches_pre)}")
for item in matches_pre:
    print(f"   [{item['shard']}] '{item['match']}' in: {item['snippet']}")

print(f"\n3. Spaced o' clock: {len(matches_oclock)}")
for item in matches_oclock[:20]:
    print(f"   [{item['shard']}] '{item['match']}' in: {item['snippet']}")
