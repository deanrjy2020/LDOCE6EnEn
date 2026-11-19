"""Analyze space_before_punct
"""

from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

re_sp_p = re.compile(r"(\w+)\s+([,\.?!;:])")

by_tag = Counter()
samples_by_tag = {}

for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""
        m = re_sp_p.findall(val)
        if m:
            by_tag[tag] += len(m)
            if tag not in samples_by_tag:
                samples_by_tag[tag] = []
            if len(samples_by_tag[tag]) < 5:
                samples_by_tag[tag].append((line_idx, m, val))

print("=== Space Before Punctuation by Tag ===")
for tag, cnt in by_tag.most_common():
    print(f"{tag:15}: {cnt}")

print("\n=== Samples for DEFINE ===")
for item in samples_by_tag.get("DEFINE", []):
    print(f"Line {item[0]}: {item[1]} in: {item[2]}")

print("\n=== Samples for EXAMPLE ===")
for k in samples_by_tag:
    if k.startswith("EXAMPLE"):
        for item in samples_by_tag[k][:3]:
            print(f"Line {item[0]} [{k}]: {item[1]} in: {item[2]}")
