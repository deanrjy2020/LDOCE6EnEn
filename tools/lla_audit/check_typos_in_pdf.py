"""Cross reference detected typos against original PDF pages
"""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent.parent
PDF_PAGES_PATH = ROOT / "build" / "LLA" / "pdf_pages.json"

with open(PDF_PAGES_PATH, "r", encoding="utf-8") as f:
    pages = json.load(f)

typos_to_check = [
    ("agression", "armed/foreign/military etc agression"),
    ("aquitted", "Mrs Lundy's alleged assailants were aquitted"),
    ("completly", "A switch to completly different new foods"),
    ("laywer", "defense laywer"),
    ("critize", "not afraid to critize strongly"),
    ("widepread", "There has been widepread flooding"),
    ("vistors", "To satisfy vistors' curiosity"),
    ("informaion", "and not on informaion"),
    ("poeple", "Some poeple in the UK were worried"),
    ("managd", "Britain managd to remain at peace"),
    ("revisting", "Johnson will be revisting all his old haunts"),
    ("harrassment", "complaining about sexual harrassment"),
    ("compamy", "future of the compamy in return"),
    ("braod", "replace the old highway with a braod"),
    ("attourney", "after Mr. Lamb's attourney argued"),
    ("scrurrying", "rats and mice scrurrying around"),
    ("obained", "Instructions can also be obained in Braille"),
    ("frightrened", "Small children are often frightrened"),
    ("aggresssion", "who show no aggresssion towards them"),
    ("chariman", "elect somebody leader/chariman/president"),
    ("He' s", "He' s a grown man"),
    ("that 'd", "Sure, that 'd be great"),
    ("a expert", "Even a expert would find it hard"),
    ("a example", "giving a example which is typical"),
    ("a old", "he's a old pro"),
    ("a only a", "has a only a relatively narrow strip"),
    ("however however", "however however adj/adv"),
    ("somethingor", "think somethingor someone"),
    ("ofsb", "take it out ofsb"),
]

print("=== Checking whether typos are present in PDF text ===")
for word, phrase in typos_to_check:
    found_in_pdf = False
    for p_no, text in pages.items():
        if word in text:
            found_in_pdf = True
            print(f"[{word}] found in PDF Page {p_no}")
            idx = text.find(word)
            snip = text[max(0, idx-40):min(len(text), idx+60)].replace('\n', ' ')
            print(f"   Snippet: ...{snip}...")
            break
    if not found_in_pdf:
        # Search the phrase without the typo to see what the PDF actually says!
        clean_words = [w for w in re.findall(r"\w+", phrase) if w != word][:4]
        q = r"[^\w]+".join(re.escape(w) for w in clean_words)
        m_found = False
        for p_no, text in pages.items():
            m = re.search(q, text, re.IGNORECASE)
            if m:
                m_found = True
                idx = m.start()
                snip = text[max(0, idx-20):min(len(text), idx+100)].replace('\n', ' ')
                print(f"[{word}] NOT in PDF text as typo, but context found on Page {p_no}:")
                print(f"   Snippet: ...{snip}...")
                break
        if not m_found:
            print(f"[{word}] context not found in PDF")
