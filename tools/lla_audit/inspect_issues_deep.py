"""Deep inspection of extracted_lla.txt for English language problems.
"""

import collections
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"


def inspect():
    with open(LLA_PATH, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    print(f"Total lines: {len(lines)}")

    # Let's inspect contraction spacing:
    # We want genuine typos like He' s, didn' t, won' t, but not quotes like: 'hi-tech', 'a', etc.
    # A contraction is typically: word + ' + (s|t|d|ll|re|ve|m) where the word is letters.
    # If preceded by space and followed by word, it might be an open single quote!
    # e.g. "a range of 'hi-tech homes" -> the single quote is opening quote for 'hi-tech'.
    # A true spaced contraction is: letters + ' + space + (s|t|d|m|ll|re|ve) + space/punct.
    spaced_contractions = []
    re_spaced_contraction = re.compile(r"\b([A-Za-z]+)'\s+(s|t|d|m|ll|re|ve)\b")

    for line_idx, line in enumerate(lines, 1):
        for part in line.split("@@")[1:]:
            for m in re_spaced_contraction.finditer(part):
                spaced_contractions.append((line_idx, m.group(0), part))

    print(f"\n--- Spaced Contractions: {len(spaced_contractions)} ---")
    for item in spaced_contractions:
        print(f"Line {item[0]}: '{item[1]}' in: {item[2]}")

    # Inspect reverse: word + space + ' + contraction letter
    re_space_before_apo = re.compile(r"\b([A-Za-z]+)\s+'(s|t|d|m|ll|re|ve)\b")
    space_before_apo = []
    for line_idx, line in enumerate(lines, 1):
        for part in line.split("@@")[1:]:
            for m in re_space_before_apo.finditer(part):
                # Check if it was an open quote like: he said 'something
                space_before_apo.append((line_idx, m.group(0), part))

    print(f"\n--- Space Before Contraction Apostrophe: {len(space_before_apo)} ---")
    for item in space_before_apo:
        print(f"Line {item[0]}: '{item[1]}' in: {item[2]}")

    # Inspect quote mismatches: "word' or 'word"
    # e.g., starting with " and ending with '
    quote_mismatches = []
    re_double_then_single = re.compile(r'"([^"]*?)\'')
    re_single_then_double = re.compile(r'\'([^\']*?)"')
    for line_idx, line in enumerate(lines, 1):
        for part in line.split("@@")[1:]:
            # check double quote then single quote
            for m in re_double_then_single.finditer(part):
                # if there is no closing double quote and it's a short quoted term
                content = m.group(1)
                if len(content) < 60 and not content.endswith("'"):
                    quote_mismatches.append((line_idx, f'"{content}\'', part))

    print(f"\n--- Mixed Quotes (starts with \" ends with '): {len(quote_mismatches)} ---")
    for item in quote_mismatches[:20]:
        print(f"Line {item[0]}: {item[1]} in: {item[2]}")

    # Check odd number of double quotes in an example or definition
    odd_quotes = []
    for line_idx, line in enumerate(lines, 1):
        parts = line.split("@@")
        for p in parts[1:]:
            cnt = p.count('"')
            if cnt % 2 != 0:
                odd_quotes.append((line_idx, p))

    print(f"\n--- Odd Double Quotes: {len(odd_quotes)} ---")
    for item in odd_quotes[:15]:
        print(f"Line {item[0]}: {item[1]}")


if __name__ == "__main__":
    inspect()
