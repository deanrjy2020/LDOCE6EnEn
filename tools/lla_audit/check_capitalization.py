"""Check capitalization issues in examples:
1. Examples that look like full sentences but start with lowercase
2. Days of week or months in lowercase
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

days_months = [
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
    "january", "february", "march", "april", "may", "june", "july", "august",
    "september", "october", "november", "december"
]

cap_issues = []

for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""

        # Check days/months in lowercase
        for dm in days_months:
            if dm == "may":
                continue # modal verb 'may' is lowercase
            # Check standalone word
            m = re.findall(rf"\b{dm}\b", val)
            if m:
                cap_issues.append((line_idx, tag, "lowercase_day_month", dm, val))

        # Check if an example ends with a full stop but starts with lowercase
        if tag.startswith("EXAMPLE"):
            v_strip = val.strip()
            # If starts with lowercase letter and ends with . or ? or !
            if v_strip and v_strip[0].islower() and v_strip[-1] in ('.', '?', '!'):
                # Exclude examples starting with lowercase when they are clauses, e.g. "which means..."
                cap_issues.append((line_idx, tag, "lowercase_sentence_start", v_strip[0], val))

print(f"Capitalization anomalies: {len(cap_issues)}")
for item in cap_issues[:20]:
    print(f"Line {item[0]} [{item[1]}] ({item[2]}): '{item[3]}' in: {item[4]}")
