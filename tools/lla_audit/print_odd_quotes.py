"""Print all 61 odd double quotes cases
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REPORT_PATH = ROOT / "build" / "LLA" / "english_issues_report.json"

with open(REPORT_PATH, "r", encoding="utf-8") as f:
    report = json.load(f)

odd_quotes = [q for q in report["quote_mismatches"] if q["type"] == "odd_double_quotes"]
print(f"Total odd double quotes: {len(odd_quotes)}\n")

for i, item in enumerate(odd_quotes, 1):
    print(f"{i}. Line {item['line']} [{item['tag']}]:")
    print(f"   {item['context']}")
