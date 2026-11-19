"""Check the truncated part of typo candidates
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
ANOMALIES_PATH = ROOT / "build" / "LLA" / "lowercase_spelling_anomalies.json"

with open(ANOMALIES_PATH, "r", encoding="utf-8") as f:
    words = json.load(f)

for w, occurrences in words.items():
    occ = occurrences[0]
    line = occ["line"]
    if 1889 <= line <= 3300:
        # Check if potential typo
        if not any(w.endswith(sfx) for sfx in ("our", "oured", "ouring", "ourful", "ourless", "re", "res", "ise", "ised", "ises", "ising", "isable", "isation", "isations", "yse", "ysed", "ysing")):
            print(f"Line {line} [{occ['tag']}]: '{w}' -> cand: '{occ['candidate']}'")
            print(f"   Context: {occ['context']}")
