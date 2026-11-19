"""Check punctuation errors in examples and definitions:
1. Double periods / commas / question marks / exclamation marks
2. Examples not ending with proper punctuation (. ? ! " ')
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

re_double_punct = re.compile(r"([,\?!;:]\s*[,\?!;:]|(?<!\.)\.\.(?!\.))")

punct_issues = []
examples_no_end_punct = []

for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""

        # Double punctuation
        m_dp = re_double_punct.findall(val)
        if m_dp:
            for p in m_dp:
                punct_issues.append((line_idx, tag, p, val))

        # Check examples ending punctuation
        if tag.startswith("EXAMPLE"):
            v_strip = val.strip()
            if v_strip and v_strip[-1] not in ('.', '?', '!', '"', "'", ')'):
                examples_no_end_punct.append((line_idx, tag, val))

print(f"Double punct issues: {len(punct_issues)}")
for item in punct_issues[:20]:
    print(f"Line {item[0]} [{item[1]}]: '{item[2]}' in: {item[3]}")

print(f"\nExamples without ending punctuation: {len(examples_no_end_punct)}")
for item in examples_no_end_punct[:20]:
    print(f"Line {item[0]} [{item[1]}]: {item[2]}")
