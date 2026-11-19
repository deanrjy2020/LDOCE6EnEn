"""Check more grammar patterns in definitions and glosses
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

patterns = [
    (re.compile(r"\b(at|in|on|to|from)\s+the\s+(end|start|beginning|middle)\s+of\s+([a-z]+)\b", re.IGNORECASE), "missing article before count noun"),
    (re.compile(r"\buse this (to|when|especially|about)\b", re.IGNORECASE), "check"),
]

re_end_of = re.compile(r"\b(at|in|on|to|from)\s+the\s+(end|start|beginning|middle|top|bottom)\s+of\s+([a-z]+)\b", re.IGNORECASE)

issues = []
for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""
        for m in re_end_of.finditer(val):
            w = m.group(3).lower()
            # if w is a singular count noun without article
            if w in ("letter", "sentence", "book", "page", "story", "word", "day", "month", "year", "room", "road", "street"):
                issues.append((line_idx, tag, m.group(0), val))

print(f"Issues found: {len(issues)}")
for item in issues:
    print(f"Line {item[0]} [{item[1]}]: '{item[2]}' in: {item[3]}")
