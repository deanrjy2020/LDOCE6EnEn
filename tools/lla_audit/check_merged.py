"""Check all lines for merged words, typos, and syntax issues
"""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

# 1. Look for merged words ending with 'or', 'and', 'the', 'to', 'of', 'in', 'sb', 'sth'
merged_patterns = [
    re.compile(r"\b([a-z]{3,})(or|and|the|to|of|in)\b"),
    re.compile(r"\b(or|and|the|to|of|in)([a-z]{3,})\b"),
    re.compile(r"\b([a-z]+)(sb|sth)\b"),
]

# Let's inspect all tokens
merged_found = []
for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""
        # Check sb/sth merged
        for m in re.finditer(r"\b([A-Za-z]+)(sb|sth)\b", val):
            w = m.group(1).lower()
            if w not in ("a", "the"): # e.g. ofsb
                merged_found.append((line_idx, tag, m.group(0), val))

print("=== Merged sb/sth ===")
for m in merged_found:
    print(f"Line {m[0]} [{m[1]}]: '{m[2]}' in: {m[3]}")
