"""Find lower-case words flagged by spellchecker
"""

from collections import Counter
import json
from pathlib import Path
import re
from spellchecker import SpellChecker

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

spell = SpellChecker(language='en')
# Load common British spellings and words
custom = {
    "colour", "colours", "favour", "favours", "honour", "honours", "behaviour", "harbour", "neighbour",
    "rumour", "glamour", "centre", "centred", "theatre", "theatres", "flavour", "defence", "offence",
    "licence", "practise", "travelled", "travelling", "traveller", "cancelled", "cancelling",
    "counsellor", "counsellors", "counselling", "fuelled", "quarrelled", "skilful", "fulfil",
    "instalment", "cheque", "cheques", "manoeuvre", "pyjamas", "plough", "grey", "dialogue",
    "catalogue", "analogue", "whisky", "speciality", "storey", "ageing", "judgement", "acknowledgement",
    "apologise", "recognise", "criticise", "emphasise", "organise", "analyse", "realise", "idolise",
    "publicise", "mobilise", "finalise", "prioritise", "specialise", "categorise", "generalise",
    "sympathise", "memorise", "penalise", "customise", "maximise", "minimise", "modernise",
    "standardise", "summarise", "familiarise", "privatise", "popularise", "terrorise", "vandalise",
    "utilise", "itemise", "legalise", "neutralise", "socialise", "subsidise", "authorise",
    "characterise", "dramatise", "economise", "immunise", "pressurise", "sensitise", "scrutinise",
    "stabilise", "synthesise", "traumatise", "visualise", "computerise", "capitalise", "commercialise",
    "demoralise", "deputise", "fossilise", "fantasise", "glamorise", "harmonise", "humanise",
    "hypnotise", "idealise", "legitimise", "magnetise", "materialise", "mechanise", "monopolise",
    "nationalise", "naturalise", "optimise", "ostracise", "oxidise", "pasteurise", "patronise",
    "plagiarise", "polarise", "polemicise", "politicise", "radicalise", "rationalise", "regularise",
    "reorganise", "revolutionise", "romanticise", "sanitise", "satirise", "secularise", "sensationalise",
    "serialise", "signalise", "solemnise", "spiritualise", "sterilise", "stigmatise", "symbolise",
    "synchronise", "systematise", "tantalise", "theorise", "totalise", "tranquillise", "tyrannise",
    "urbanise", "vaporise", "vulcanise", "westernise", "womanise",
    "luvvies", "luvvie", "soppy", "c'mon", "fess", "chug", "artsy-fartsy", "info", "hi-tech",
    "high-tech", "state-of-the-art", "add-on", "add-ons", "infomercial", "ballpark",
    "band-aid", "styrofoam", "whilst", "learnt", "spilt", "dreamt", "burnt", "smelt", "leapt",
    "tailback", "breadknife", "snivelling", "colourblind", "unshakeable", "skilfully"
}
spell.word_frequency.load_words(custom)

with open(LLA_PATH, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

lowercase_unknowns = []

for line_idx, line in enumerate(lines, 1):
    parts = line.split("@@")
    topic = parts[0]
    i = 1
    while i < len(parts):
        tag = parts[i]
        val = parts[i+1] if i + 1 < len(parts) else ""
        i += 2
        # Look for tokens that are completely lowercase in the text
        # (avoid proper nouns that are capitalized)
        for m in re.finditer(r"\b([a-z]{4,})\b", val):
            word = m.group(1)
            # Skip if followed by / preceded by hyphen (part of compound)
            start = m.start()
            end = m.end()
            if start > 0 and val[start-1] == "-":
                continue
            if end < len(val) and val[end] == "-":
                continue

            if spell.unknown([word]):
                # If spellchecker doesn't know it, check if plural of known word
                if word.endswith("s") and not spell.unknown([word[:-1]]):
                    continue
                if word.endswith("es") and not spell.unknown([word[:-2]]):
                    continue
                if word.endswith("ed") and not spell.unknown([word[:-1]]):
                    continue
                if word.endswith("ed") and not spell.unknown([word[:-2]]):
                    continue
                if word.endswith("ing") and not spell.unknown([word[:-3]]):
                    continue
                if word.endswith("ing") and not spell.unknown([word[:-4]]):
                    continue
                if word.endswith("ly") and not spell.unknown([word[:-2]]):
                    continue
                if word.endswith("er") and not spell.unknown([word[:-1]]):
                    continue
                if word.endswith("er") and not spell.unknown([word[:-2]]):
                    continue
                if word.endswith("est") and not spell.unknown([word[:-2]]):
                    continue

                candidates = spell.candidates(word)
                candidate = list(candidates)[0] if candidates else ""
                lowercase_unknowns.append({
                    "line": line_idx,
                    "tag": tag,
                    "word": word,
                    "candidate": candidate,
                    "context": val
                })

print(f"Total lowercase unknown words: {len(lowercase_unknowns)}")

# Deduplicate by word
unique_words = {}
for u in lowercase_unknowns:
    w = u["word"]
    if w not in unique_words:
        unique_words[w] = []
    unique_words[w].append(u)

print(f"Unique unknown words: {len(unique_words)}")

# Save to json
with open(ROOT / "build" / "LLA" / "lowercase_spelling_anomalies.json", "w", encoding="utf-8") as out:
    json.dump(unique_words, out, indent=2, ensure_ascii=False)

for w, occurrences in list(unique_words.items())[:60]:
    occ = occurrences[0]
    print(f"Word: '{w}' -> maybe '{occ['candidate']}' (Line {occ['line']})")
    print(f"   Context: {occ['context'][:100]}")
