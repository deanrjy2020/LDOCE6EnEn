"""Extract all words from LDOCE6 entries to form a master vocabulary,
then find all unknown words in extracted_lla.txt.
"""

from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
ENTRIES_DIR = ROOT / "dictionary" / "entries"
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"


def build_vocab():
    print("Building vocabulary from dictionary entries...")
    vocab = set()
    # We can also add common English words
    for p in sorted(ENTRIES_DIR.glob("part-*.txt")):
        with open(p, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
            # Find all words
            words = re.findall(r"\b[A-Za-z]+(?:'[A-Za-z]+)?\b", text)
            for w in words:
                vocab.add(w.lower())
    print(f"Built vocabulary of {len(vocab)} unique words from LDOCE6 entries.")
    return vocab


def check_spelling(vocab):
    with open(LLA_PATH, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    print(f"Checking spelling in {len(lines)} LLA lines...")

    lla_words = Counter()
    word_locations = {}

    for line_idx, line in enumerate(lines, 1):
        parts = line.split("@@")
        topic = parts[0]
        i = 1
        while i < len(parts):
            tag = parts[i]
            val = parts[i+1] if i + 1 < len(parts) else ""
            i += 2
            for m in re.finditer(r"\b[A-Za-z]+(?:'[A-Za-z]+)?\b", val):
                w = m.group(0)
                wl = w.lower()
                lla_words[wl] += 1
                if wl not in word_locations:
                    word_locations[wl] = []
                if len(word_locations[wl]) < 3:
                    word_locations[wl].append((line_idx, tag, val))

    print(f"Total unique words in LLA: {len(lla_words)}")

    unknown = []
    for w, count in lla_words.items():
        if w not in vocab:
            # Check without apostrophe or simple forms
            w_strip = w.replace("'", "")
            if w_strip not in vocab:
                unknown.append((w, count, word_locations[w]))

    unknown.sort(key=lambda x: x[1])
    print(f"Total words in LLA not in LDOCE6 entries vocabulary: {len(unknown)}")

    # Let's inspect the unknown words
    with open(ROOT / "build" / "LLA" / "unknown_words.json", "w", encoding="utf-8") as out:
        json.dump([{"word": u[0], "count": u[1], "locations": u[2]} for u in unknown], out, indent=2, ensure_ascii=False)

    print("\nSample unknown words with count <= 3:")
    for u in unknown[:50]:
        loc = u[2][0]
        print(f"  Word: '{u[0]}' (count {u[1]}) in Line {loc[0]} [{loc[1]}]: {loc[2][:100]}")


if __name__ == "__main__":
    v = build_vocab()
    check_spelling(v)
