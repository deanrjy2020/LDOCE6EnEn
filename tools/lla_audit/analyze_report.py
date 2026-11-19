"""Analyze the issues in english_issues_report.json
"""

from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REPORT_PATH = ROOT / "build" / "LLA" / "english_issues_report.json"

with open(REPORT_PATH, "r", encoding="utf-8") as f:
    report = json.load(f)

print("=== 1. SPACING & CONTRACTIONS ===")
for item in report["spacing_and_contractions"]:
    print(f"Line {item['line']} [{item['tag']}]: {item['match']} -> fix: {item['fix']}")
    print(f"   Context: {item['context']}")

print("\n=== 2. ARTICLE ERRORS ===")
for item in report["article_errors"]:
    print(f"Line {item['line']} [{item['tag']}]: {item['match']}")
    print(f"   Context: {item['context']}")

print("\n=== 3. REPEATED WORDS ===")
for item in report["repeated_words"]:
    print(f"Line {item['line']} [{item['tag']}]: {item['match']}")
    print(f"   Context: {item['context']}")

print("\n=== 4. STRUCTURAL / DEFINITIONS ===")
for item in report["phrase_and_def_structural"]:
    print(f"Line {item['line']} [{item['tag']}]: {item['type']} -> {item.get('phrase') or item.get('def') or item.get('variant')}")
    print(f"   Context: {item['context']}")

print("\n=== 5. ODD DOUBLE QUOTES (Sample) ===")
odd_quotes = [q for q in report["quote_mismatches"] if q["type"] == "odd_double_quotes"]
print(f"Total odd double quotes: {len(odd_quotes)}")
for item in odd_quotes[:20]:
    print(f"Line {item['line']} [{item['tag']}]: {item['context']}")

print("\n=== 6. MIXED QUOTES (starts with \", ends with ') ===")
double_single = [q for q in report["quote_mismatches"] if q["type"] == "double_open_single_close"]
print(f"Total double-open single-close: {len(double_single)}")
# Filter out those where it was just a contraction inside dialogue like: "I'd like..."
true_quote_errs = []
for q in double_single:
    # If the match looks like a word or title, e.g. "URGENT', "Carmen', "Moonwalk'
    m = q["match"]
    if not any(m.endswith(f"'{c}") for c in ("s", "t", "d", "m", "ll", "re", "ve")):
        true_quote_errs.append(q)
print(f"True mixed quote errors (not contraction): {len(true_quote_errs)}")
for item in true_quote_errs[:25]:
    print(f"Line {item['line']} [{item['tag']}]: {item['match']} in: {item['context']}")
