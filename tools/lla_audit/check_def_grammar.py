"""Scan definitions for grammar mistakes (missing articles, wrong prepositions, etc.)
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

patterns = [
    (re.compile(r"\bend of letter\b", re.IGNORECASE), "end of a letter"),
    (re.compile(r"\bsuffering for the effects\b", re.IGNORECASE), "suffering from the effects"),
    (re.compile(r"\buse this about a person which\b", re.IGNORECASE), "person who"),
    (re.compile(r"\btype of a\b", re.IGNORECASE), "type of"),
    (re.compile(r"\ba another\b", re.IGNORECASE), "another"),
    (re.compile(r"\bthe another\b", re.IGNORECASE), "the other"),
    (re.compile(r"\ban other\b", re.IGNORECASE), "another"),
    (re.compile(r"\bevery other days\b", re.IGNORECASE), "every other day"),
    (re.compile(r"\baccording of\b", re.IGNORECASE), "according to"),
    (re.compile(r"\bdifferent than\b", re.IGNORECASE), "different from"),
    (re.compile(r"\bdepend of\b", re.IGNORECASE), "depend on"),
    (re.compile(r"\bcomprise of\b", re.IGNORECASE), "comprise"),
]

for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""
        for pat, note in patterns:
            m = pat.search(val)
            if m:
                print(f"Line {line_idx} [{tag}]: matched '{m.group(0)}' ({note}) in:\n   {val}")
