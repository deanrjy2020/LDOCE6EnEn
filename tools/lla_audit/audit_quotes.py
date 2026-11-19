"""Deep scan of quotation marks issues
"""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

quote_issues = []

# Pattern 1: A word or phrase enclosed in " ... ' (double open, single close)
re_double_single = re.compile(r'"([A-Za-z0-9\s,.-]+)\'')
# Pattern 2: A word or phrase enclosed in ' ... " (single open, double close)
re_single_double = re.compile(r'\'([A-Za-z0-9\s,.-]+)"')

for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""

        # Check double-single
        for m in re_double_single.finditer(val):
            inside = m.group(1)
            # Make sure it's not a contraction at the end like "I don't
            if not any(inside.endswith(f"'{c}") for c in ("t", "s", "d", "m", "ll", "ve", "re")):
                # Check if it was part of normal dialogue with quotes
                # e.g., if there's no matching double quote later
                quote_issues.append((line_idx, tag, "double_open_single_close", m.group(0), val))

        # Check single-double
        for m in re_single_double.finditer(val):
            inside = m.group(1)
            quote_issues.append((line_idx, tag, "single_open_double_close", m.group(0), val))

        # Check unbalanced double quotes where total double quotes is odd
        d_count = val.count('"')
        if d_count % 2 != 0:
            quote_issues.append((line_idx, tag, "odd_double_quotes", f'count={d_count}', val))

print(f"Total potential quote issues: {len(quote_issues)}")

# Filter and classify
filtered = []
for q in quote_issues:
    typ = q[2]
    val = q[4]
    # If odd_double_quotes, check if it's because of a single stray quote
    if typ == "odd_double_quotes":
        filtered.append(q)
    elif typ in ("double_open_single_close", "single_open_double_close"):
        # check if truly unmatched
        filtered.append(q)

print(f"Filtered count: {len(filtered)}")
with open(ROOT / "build" / "LLA" / "quotes_audit.json", "w", encoding="utf-8") as out:
    json.dump([{"line": q[0], "tag": q[1], "type": q[2], "match": q[3], "val": q[4]} for q in filtered], out, indent=2, ensure_ascii=False)

# Let's inspect unique lines
lines_with_quote_issues = set(q[0] for q in filtered)
print(f"Unique lines with quote issues: {len(lines_with_quote_issues)}")

for q in filtered[:30]:
    print(f"Line {q[0]} [{q[1]}] ({q[2]}): {q[3]}")
    print(f"   Context: {q[4]}")
