"""Check all 265 unknown words from lowercase_spelling_anomalies.json
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
ANOMALIES_PATH = ROOT / "build" / "LLA" / "lowercase_spelling_anomalies.json"

with open(ANOMALIES_PATH, "r", encoding="utf-8") as f:
    words = json.load(f)

# Common British spellings, foreign borrowings, contractions stripped of apostrophe, or onomatopoeia:
known_valid = {
    # contractions stripped of 't
    "hasn", "doesn", "shouldn", "wouldn", "didn", "wasn", "weren", "couldn", "aren", "hadn",
    "mustn", "needn", "shan", "won",
    # British -re
    "metres", "fibre", "fibres", "kilometres", "millimetre", "lacklustre", "theatre", "theatres",
    "centre", "centred", "lustre", "sceptre", "sepulchre", "manoeuvre", "calibre",
    # British -our
    "favourite", "humour", "favourable", "neighbourhood", "misbehaviour", "labour", "demeanour",
    "colourful", "colourless", "harbour", "rumour", "rumours", "odour", "saviour", "rigour",
    "fervour", "candour", "splendour",
    # British -ise / -ising
    "realising", "immobilise", "revolutionising", "apologise", "recognise", "criticise",
    "emphasise", "organise", "analyse", "realise", "publicise", "finalise", "specialise",
    "categorise", "generalise", "sympathise", "memorise", "customise", "maximise", "minimise",
    "modernise", "standardise", "summarise", "familiarise", "privatise", "popularise", "terrorise",
    "vandalise", "utilise", "authorise", "characterise", "dramatise", "economise", "immunise",
    "pressurise", "scrutinise", "stabilise", "synthesise", "traumatise", "visualise", "computerise",
    "capitalise", "commercialise", "demoralise", "deputise", "fossilise", "fantasise", "glamorise",
    "harmonise", "humanise", "hypnotise", "idealise", "legitimise", "magnetise", "materialise",
    "mechanise", "monopolise", "nationalise", "naturalise", "optimise", "ostracise", "pasteurise",
    "patronise", "plagiarise", "polarise", "polemicise", "politicise", "radicalise", "rationalise",
    "regularise", "reorganise", "revolutionise", "romanticise", "sanitise", "satirise", "secularise",
    "sensationalise", "serialise", "signalise", "solemnise", "spiritualise", "sterilise", "stigmatise",
    "symbolise", "synchronise", "systematise", "tantalise", "theorise", "totalise", "tranquillise",
    "tyrannise", "urbanise", "vaporise", "vulcanise", "westernise", "womanise", "unauthorised",
    # British spelling variations
    "woollen", "sceptical", "aluminium", "palaeontologists", "turnround", "marvellous",
    "draughty", "jewellery", "chequebook", "clientele", "furore", "cetera", "maitre", "intro",
    "airforce", "handcarved", "coathanger", "balljoint", "thuh", "cert", "ssss", "goosepimples",
    "rockbottom", "giftvoucher", "southside", "vanload"
}

genuine_typos = []
review_needed = []

for w, occurrences in words.items():
    if w in known_valid:
        continue
    # Check if ends with standard inflection of known_valid
    if any(w.startswith(kv) for kv in ("colour", "humour", "favour", "labour", "neighbour", "harbour", "licence")):
        continue

    # Let's inspect
    occ = occurrences[0]
    review_needed.append((w, occ["candidate"], occ["line"], occ["tag"], occ["context"]))

print(f"Total words needing review: {len(review_needed)}\n")
for w, cand, line, tag, ctx in review_needed:
    print(f"[{w}] (line {line}, {tag}) -> candidate: '{cand}'")
    print(f"    Context: {ctx}")
