"""Check brackets [] and {} in extracted_lla.txt
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""
        if "[" in val or "]" in val or "{" in val or "}" in val:
            print(f"Line {line_idx} [{tag}]: {val}")
