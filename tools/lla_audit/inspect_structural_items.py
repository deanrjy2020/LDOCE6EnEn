"""Inspect suspicious structural items from suspicious_items.tsv
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

target_lines = [1612, 2058, 2286, 2403, 2550, 2848, 2920, 3116, 4531, 4694]

for ln in target_lines:
    line = lines[ln - 1]
    print(f"=== Line {ln} ===")
    parts = line.split("@@")
    print(f"Topic: {parts[0]}")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""
        if tag.startswith("PHRASE") or tag in ("DEFINE", "VARIANT") or len(val) < 20:
            print(f"  {tag}: {val}")
    print()
