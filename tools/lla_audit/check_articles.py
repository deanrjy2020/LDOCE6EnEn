"""Check all article occurrences (a vs an) in extracted_lla.txt
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

re_a_vowel = re.compile(r"\b(a)\s+([a-z]+)\b", re.IGNORECASE)
re_an_consonant = re.compile(r"\b(an)\s+([a-z]+)\b", re.IGNORECASE)

# Valid exceptions
vowel_sound_consonants = {"hour", "hours", "hourly", "honest", "honesty", "honestly", "honor", "honors", "honour", "honours", "honorable", "honourable", "heir", "heirs", "heiress", "herb", "herbs"}
consonant_sound_vowels = {
    "university", "universities", "universal", "uniform", "uniforms", "unique",
    "unit", "units", "united", "union", "unions", "unanimous", "unilateral",
    "user", "users", "use", "useful", "useless", "usual", "usually", "usurp",
    "utensil", "utensils", "utility", "utopia", "utopian", "european", "europeans",
    "euro", "euros", "euphemism", "eulogy", "euphoria", "one", "ones", "once",
    "used", "unisex"
}

article_issues = []

for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""

        for m in re_a_vowel.finditer(val):
            w = m.group(2).lower()
            if w[0] in "aeiou":
                if w not in consonant_sound_vowels and not w.startswith(("one-", "one", "u-", "euro")):
                    article_issues.append((line_idx, tag, m.group(0), val))

        for m in re_an_consonant.finditer(val):
            w = m.group(2).lower()
            if w[0] not in "aeiou":
                if w not in vowel_sound_consonants and not w.startswith(("f-", "m-", "n-", "s-", "x-", "h-")):
                    article_issues.append((line_idx, tag, m.group(0), val))

print(f"Total article anomalies: {len(article_issues)}")
for item in article_issues:
    print(f"Line {item[0]} [{item[1]}]: '{item[2]}' in: {item[3]}")
