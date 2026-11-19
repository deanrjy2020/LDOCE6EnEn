"""Find all double punctuation and malformed punctuation
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

patterns = [
    (re.compile(r",,"), "double comma"),
    (re.compile(r";;"), "double semicolon"),
    (re.compile(r"::"), "double colon"),
    (re.compile(r"\?\?"), "double question mark"),
    (re.compile(r"!!"), "double exclamation mark"),
    (re.compile(r",\."), "comma dot"),
    (re.compile(r"\.,"), "dot comma"),
    (re.compile(r"\?\."), "question mark dot"),
    (re.compile(r"!\."), "exclamation mark dot"),
    (re.compile(r"\. -"), "dot hyphen"),
    (re.compile(r"[a-z]\s+\.(?!\.)"), "space before single dot"),
    (re.compile(r"[a-z]\s+,(?!\s*(?:what|how|where|etc))"), "space before comma in body"),
]

for pat, desc in patterns:
    matches = []
    for line_idx, line in enumerate(lines, 1):
        parts = line.split("@@")
        for i in range(1, len(parts), 2):
            tag = parts[i]
            val = parts[i+1] if i + 1 < len(parts) else ""
            if pat.search(val):
                matches.append((line_idx, tag, val))
    print(f"{desc:25}: {len(matches)}")
    for m in matches[:5]:
        print(f"   Line {m[0]} [{m[1]}]: {m[2]}")
