"""Filter spelling candidates from report
"""

from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REPORT_PATH = ROOT / "build" / "LLA" / "english_issues_report.json"

with open(REPORT_PATH, "r", encoding="utf-8") as f:
    report = json.load(f)

# Count candidate frequencies
candidates = Counter(item["word"] for item in report["spelling_errors"])

print(f"Total spelling candidate instances: {len(report['spelling_errors'])}")
print(f"Total unique candidate words: {len(candidates)}")

# Print low frequency words (freq 1 or 2) with their contexts
freq1_2 = [item for item in report["spelling_errors"] if candidates[item["word"]] <= 2]

# Group by word
by_word = {}
for item in freq1_2:
    w = item["word"]
    if w not in by_word:
        by_word[w] = []
    by_word[w].append(item)

# Save to json for systematic review
with open(ROOT / "build" / "LLA" / "rare_spelling_candidates.json", "w", encoding="utf-8") as out:
    json.dump(by_word, out, indent=2, ensure_ascii=False)

print(f"Rare words saved to rare_spelling_candidates.json. Total rare words: {len(by_word)}")

# Let's inspect a sample of them
for i, (w, items) in enumerate(list(by_word.items())[:40]):
    print(f"{i+1}. Word: '{w}' (Line {items[0]['line']})")
    print(f"   Context: {items[0]['context'][:120]}")
