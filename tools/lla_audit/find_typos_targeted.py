"""Find all genuine typos from review_needed
"""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
ANOMALIES_PATH = ROOT / "build" / "LLA" / "lowercase_spelling_anomalies.json"

with open(ANOMALIES_PATH, "r", encoding="utf-8") as f:
    words = json.load(f)

# Skip legitimate British / foreign / technical words
ignore_exact = {
    "programme", "programmes", "program", "multicoloured", "odourless", "dotcom", "dotcoms",
    "stockmarket", "speechwriting", "tech", "stellamary", "snailmail", "businesspeople",
    "litres", "presidente", "woodframe", "sportscar", "victimise", "tribespeople", "cafe",
    "mouldy", "appetising", "showbusiness", "organisation", "handprint", "unfavourable",
    "coli", "centimetres", "divorcee", "paediatrician", "uncarbonated", "underworked",
    "counterterrorist", "vigour", "centimetre", "precis", "sympathising", "sympathisers",
    "aircrash", "songsheet", "cashpoint", "belabour", "savoury", "voicemail", "bollock",
    "bollocked", "lunchbreaks", "draughts", "musart", "winemaking", "endeavour",
    "endeavouring", "waterskiing", "epitomise", "trivialise", "acclimatise", "acclimatised",
    "lifejackets", "plumbline", "handwash", "woollens", "handwashed", "defenceless",
    "vapour", "roadsweeper", "civilising", "egalite", "fraternite", "civilised", "filename",
    "furore", "cetera", "maitre", "intro", "airforce", "handcarved", "coathanger",
    "balljoint", "thuh", "cert", "ssss", "goosepimples", "rockbottom", "giftvoucher",
    "southside", "vanload", "woollen", "sceptical", "aluminium", "palaeontologists",
    "turnround", "marvellous", "draughty", "jewellery", "chequebook", "clientele",
    "unauthorised", "realising", "immobilise", "revolutionising"
}

typo_candidates = []

for w, occurrences in words.items():
    if w in ignore_exact:
        continue
    # skip British spellings: -our, -re, -ise, -isation, -ising, -ised, -yse
    if any(w.endswith(sfx) for sfx in ("our", "oured", "ouring", "ourful", "ourless", "re", "res", "ise", "ised", "ises", "ising", "isable", "isation", "isations", "yse", "ysed", "ysing")):
        continue
    # skip compounds made of two known English words
    # e.g., notebook, carload
    occ = occurrences[0]
    typo_candidates.append((w, occ["candidate"], occ["line"], occ["tag"], occ["context"]))

print(f"Candidates to check: {len(typo_candidates)}")
for w, cand, line, tag, ctx in typo_candidates:
    print(f"Line {line} [{tag}]: '{w}' -> cand: '{cand}'")
    print(f"   Context: {ctx}")
