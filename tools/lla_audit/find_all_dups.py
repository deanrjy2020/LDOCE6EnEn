"""Search for all duplicated words across all tags
"""

from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

re_dup = re.compile(r"\b([A-Za-z]{2,})\s+\1\b", re.IGNORECASE)

ignore = {
    "that", "had", "can", "bye", "no", "so", "well", "knock", "ha",
    "dum", "chop", "hear", "very", "chug", "tick", "tock", "clack",
    "yum", "tut", "pooh", "pom", "yo", "hubba", "twenty", "night",
    "her", "him", "them", "us", "you", "me", "something", "somebody"
}

dups = []
for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    # check topic
    topic = parts[0]
    m_top = re_dup.findall(topic)
    if m_top:
        for w in m_top:
            if w.lower() not in ignore:
                dups.append((line_idx, "TOPIC", f"{w} {w}", topic))

    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""
        m = re_dup.findall(val)
        if m:
            for w in m:
                wl = w.lower()
                if wl not in ignore:
                    # check if valid syntax like "to to", "in in", "at at", "for for"
                    if wl in ("to", "in", "at", "for", "on", "with", "as"):
                        # check context
                        if wl == "to" and "talking to to agree" in val:
                            continue
                        if wl == "in" and "lived in in the past" in val:
                            continue
                        if wl == "in" and "stand-in in the" in val:
                            continue
                        if wl == "in" and "push in in front of" in val:
                            continue
                        if wl == "at" and "yelled at at school" in val:
                            continue
                        if wl == "for" and "waited for for a long time" in val:
                            continue
                    if wl == "eight" and "zero eight eight zero one" in val:
                        continue
                    if wl == "all" and "know-all all the time" in val:
                        continue

                    dups.append((line_idx, tag, f"{w} {w}", val))

print(f"Total duplicates found: {len(dups)}")
for d in dups:
    print(f"Line {d[0]} [{d[1]}]: '{d[2]}' in: {d[3]}")
