"""Scan for common English typo patterns across extracted_lla.txt
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

# Common typo patterns
common_typos = {
    "teh": "the", "adn": "and", "taht": "that", "wiht": "with", "form": None,
    "untill": "until", "seperate": "separate", "seperated": "separated", "seperately": "separately",
    "definately": "definitely", "occured": "occurred", "occuring": "occurring", "occurrance": "occurrence",
    "refered": "referred", "prefered": "preferred", "transfered": "transferred",
    "embarass": "embarrass", "embarassed": "embarrassed", "embarassing": "embarrassing",
    "accomodate": "accommodate", "accomodation": "accommodation",
    "acheive": "achieve", "acheived": "achieved", "beleive": "believe", "beleived": "believed",
    "recieve": "receive", "recieved": "received", "recieving": "receiving",
    "peice": "piece", "peices": "pieces", "freind": "friend", "freinds": "friends",
    "goverment": "government", "enviroment": "environment",
    "alot": "a lot", "tommorrow": "tomorrow", "truely": "truly",
    "publically": "publicly", "suprise": "surprise", "suprised": "surprised",
    "neccessary": "necessary", "succesful": "successful", "succesfully": "successfully",
    "dissapear": "disappear", "dissapeared": "disappeared", "dissappoint": "disappoint",
    "mispell": "misspell", "mispelled": "misspelled", "grammer": "grammar",
    "pronounciation": "pronunciation", "begining": "beginning", "reccomend": "recommend",
    "wierd": "weird", "foreward": "forward", "fourty": "forty"
}

found_common = []
for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    for i in range(1, len(parts), 2):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""
        for word in re.findall(r"\b[A-Za-z]+\b", val):
            wl = word.lower()
            if wl in common_typos and common_typos[wl]:
                found_common.append((line_idx, tag, word, common_typos[wl], val))

print(f"Common typos found: {len(found_common)}")
for item in found_common:
    print(f"Line {item[0]} [{item[1]}]: '{item[2]}' -> '{item[3]}' in:\n   {item[4]}")
