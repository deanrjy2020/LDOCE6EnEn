"""Comprehensive scan of dictionary/lla/extracted_lla.txt for English language issues:
1. Typos / Spelling errors (via spellchecker)
2. Grammar and article errors (a vs an, doubled words, bad syntax)
3. Spacing and contraction errors (He' s, that 'd)
4. Punctuation errors (space before punct, missing space after punct, double punct)
5. Quotation mark errors (mismatched quotes like "word', odd quotes)
6. Extraction artifacts affecting English content (broken phrases, truncated definitions, orphaned entries)
"""

from collections import Counter
import json
from pathlib import Path
import re
import sys
from spellchecker import SpellChecker

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"
OUT_REPORT = ROOT / "build" / "LLA" / "english_issues_report.json"


def scan():
    spell = SpellChecker(language='en')
    # Add British spelling variants and common dictionary terms to spellchecker to avoid false positives
    custom_known = {
        "programme", "programmes", "colour", "colours", "colourblind", "favour", "favours", "favourable",
        "honour", "honours", "behaviour", "labour", "harbour", "neighbour", "rumour", "rumours",
        "glamour", "centre", "centred", "theatre", "theatres", "flavour", "flavours", "defence",
        "offence", "licence", "practise", "travelled", "travelling", "traveller", "cancelled",
        "cancelling", "counsellor", "counsellors", "counselling", "fuelled", "quarrelled",
        "skilful", "fulfil", "instalment", "cheque", "cheques", "manoeuvre", "pyjamas", "plough",
        "grey", "dialogue", "catalog", "catalogue", "analogue", "whisky", "speciality", "storey",
        "ageing", "judgement", "acknowledgement", "apologise", "apologised", "apologising",
        "recognise", "recognised", "recognising", "criticise", "criticised", "criticising",
        "emphasise", "emphasised", "emphasising", "organise", "organised", "organising",
        "analyse", "analysed", "analysing", "paralyse", "paralysed", "realise", "realised", "realising",
        "idolise", "idolised", "publicise", "publicised", "mobilise", "finalise", "prioritise",
        "specialise", "categorise", "generalise", "sympathise", "memorise", "penalise",
        "customise", "maximise", "minimise", "modernise", "standardise", "summarise",
        "familiarise", "privatise", "popularise", "terrorise", "vandalise", "utilise",
        "itemise", "legalise", "legitimatise", "neutralise", "socialise", "subsidise",
        "westernise", "authorise", "characterise", "dramatise", "economise", "immunise",
        "pressurise", "sensitise", "scrutinise", "stabilise", "synthesise", "traumatise",
        "visualise", "computerise", "capitalise", "commercialise", "demoralise", "deputise",
        "fossilise", "fantasise", "glamorise", "harmonise", "humanise", "hypnotise",
        "idealise", "immunise", "individualise", "jeopardise", "legitimise", "magnetise",
        "materialise", "mechanise", "monopolise", "nationalise", "naturalise", "neutralise",
        "normalise", "optimise", "ostracise", "oxidise", "pasteurise", "patronise",
        "plagiarise", "polarise", "polemicise", "politicise", "radicalise", "rationalise",
        "regularise", "reorganise", "revolutionise", "romanticise", "sanitise", "satirise",
        "secularise", "sensationalise", "serialise", "signalise", "slenderise", "solemnise",
        "specialise", "spiritualise", "sterilise", "stigmatise", "subsidise", "summarise",
        "symbolise", "synchronise", "systematise", "tantalise", "theorise", "totalise",
        "tranquillise", "tyrannise", "urbanise", "vandalise", "vaporise", "vulcanise",
        "westernise", "womanise",
        # Common proper nouns, abbreviations, colloquial words in LLA
        "uk", "usa", "us", "tv", "dvd", "pc", "re", "wrt", "etc", "ie", "eg", "ok", "aids", "fbi", "cia",
        "nasa", "un", "nato", "eu", "bbc", "cnn", "dj", "cd", "mp", "pm", "am", "pm", "la", "ny", "dc",
        "internet", "email", "e-mail", "online", "website", "webpage", "offline",
        "luvvie", "luvvies", "soppy", "c'mon", "fess", "chug", "artsy-fartsy", "ve", "ll", "re",
        "info", "hi-tech", "high-tech", "state-of-the-art", "add-on", "add-ons", "infomercial",
        "ballpark", "thespropform", "euro", "euros", "don't", "didn't", "can't", "won't",
        "isn't", "aren't", "wasn't", "weren't", "hasn't", "haven't", "hadn't", "doesn't",
        "couldn't", "shouldn't", "wouldn't", "mustn't", "it's", "that's", "there's", "what's",
        "who's", "here's", "where's", "how's", "i'm", "you're", "we're", "they're", "he's",
        "she's", "i've", "you've", "we've", "they've", "i'll", "you'll", "he'll", "she'll",
        "we'll", "they'll", "i'd", "you'd", "he'd", "she'd", "we'd", "they'd",
        "let's", "o'clock", "band-aid", "styrofoam", "prostitutes", "whilst", "learnt", "spilt",
        "dreamt", "burnt", "smelt", "leapt", "kneelt"
    }
    spell.word_frequency.load_words(custom_known)

    with open(LLA_PATH, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    results = {
        "spacing_and_contractions": [],
        "article_errors": [],
        "repeated_words": [],
        "quote_mismatches": [],
        "spelling_errors": [],
        "space_before_punctuation": [],
        "phrase_and_def_structural": [],
    }

    # Regex definitions
    re_spaced_contr = re.compile(r"\b([A-Za-z]+)'\s+(s|t|d|m|ll|re|ve)\b")
    re_space_before_apo = re.compile(r"\b([A-Za-z]+)\s+'(d|s|t|m|ll|re|ve)\b")
    re_a_vowel = re.compile(r"\b(a)\s+([aeiou][a-z]+)\b", re.IGNORECASE)
    re_an_consonant = re.compile(r"\b(an)\s+([bcdfghjklmnpqrstvwxyz][a-z]+)\b", re.IGNORECASE)
    re_repeated = re.compile(r"\b([A-Za-z]{2,})\s+\1\b", re.IGNORECASE)

    # Allowed repeated words
    allowed_doubles = {
        "that", "had", "can", "bye", "no", "so", "well", "knock", "ha",
        "dum", "chop", "hear", "very", "chug", "tick", "tock", "clack",
        "yum", "tut", "pooh", "pom", "yo", "hubba", "twenty", "night",
        "her", "him", "them", "us", "you", "me", "something", "somebody"
    }

    vowel_sound_consonants = {"hour", "hours", "hourly", "honest", "honesty", "honestly", "honor", "honors", "honour", "honours", "honorable", "honourable", "heir", "heirs", "heiress", "herb", "herbs"}
    consonant_sound_vowels = {
        "university", "universities", "universal", "uniform", "uniforms", "unique",
        "unit", "units", "united", "union", "unions", "unanimous", "unilateral",
        "user", "users", "use", "useful", "useless", "usual", "usually", "usurp",
        "utensil", "utensils", "utility", "utopia", "utopian", "european", "europeans",
        "euro", "euros", "euphemism", "eulogy", "euphoria", "one", "ones", "once",
        "one-way", "one-man", "one-off", "one-year", "one-time", "one-sided", "one-room",
        "one-third", "one-tenth", "one-day", "one-pound", "one-page", "used", "used-car"
    }

    print(f"Scanning {len(lines)} lines...")

    for line_idx, line in enumerate(lines, 1):
        parts = line.split("@@")
        topic = parts[0]

        # 1. Check line-level structure
        i = 1
        while i < len(parts):
            tag = parts[i]
            val = parts[i+1] if i + 1 < len(parts) else ""
            i += 2
            if not val:
                continue

            # Check Spaced contractions
            for m in re_spaced_contr.finditer(val):
                results["spacing_and_contractions"].append({
                    "line": line_idx,
                    "tag": tag,
                    "match": m.group(0),
                    "context": val,
                    "fix": f"{m.group(1)}'{m.group(2)}"
                })

            for m in re_space_before_apo.finditer(val):
                w = m.group(1).lower()
                c = m.group(2).lower()
                # filter out valid cases like: writes 'b' and 'd'
                if w not in ("and", "take", "write", "say", "letter", "sound", "put"):
                    results["spacing_and_contractions"].append({
                        "line": line_idx,
                        "tag": tag,
                        "match": m.group(0),
                        "context": val,
                        "fix": f"{m.group(1)}'{m.group(2)}"
                    })

            # Check Article errors
            for m in re_a_vowel.finditer(val):
                w = m.group(2).lower()
                if w not in consonant_sound_vowels and not w.startswith(("u-", "one-", "euro")):
                    # Check context: e.g. "a only a relatively"
                    results["article_errors"].append({
                        "line": line_idx,
                        "tag": tag,
                        "match": m.group(0),
                        "context": val
                    })

            for m in re_an_consonant.finditer(val):
                w = m.group(2).lower()
                if w not in vowel_sound_consonants and not w.startswith(("x-", "f-", "m-", "n-", "s-", "h-")):
                    results["article_errors"].append({
                        "line": line_idx,
                        "tag": tag,
                        "match": m.group(0),
                        "context": val
                    })

            # Check Repeated words
            for m in re_repeated.finditer(val):
                w = m.group(1).lower()
                if w not in allowed_doubles:
                    # check if syntactic like "talking to to agree" or "had lived in in the past"
                    if not (w == "to" and "to to" in val and "talk" in val) and not (w == "in" and "in in the past" in val):
                        results["repeated_words"].append({
                            "line": line_idx,
                            "tag": tag,
                            "match": m.group(0),
                            "context": val
                        })

            # Check Quote mismatches:
            # Starts with " and ends with '
            # e.g., "URGENT'
            m_qm = re.findall(r'"([^"\'\n]{1,50})\'', val)
            if m_qm:
                for q_str in m_qm:
                    results["quote_mismatches"].append({
                        "line": line_idx,
                        "tag": tag,
                        "type": "double_open_single_close",
                        "match": f'"{q_str}\'',
                        "context": val
                    })

            # Single open and double close: 'word"
            m_sqm = re.findall(r'\'([^"\'\n]{1,50})"', val)
            if m_sqm:
                for q_str in m_sqm:
                    results["quote_mismatches"].append({
                        "line": line_idx,
                        "tag": tag,
                        "type": "single_open_double_close",
                        "match": f"'{q_str}\"",
                        "context": val
                    })

            # Unmatched double quotes
            if val.count('"') % 2 != 0:
                results["quote_mismatches"].append({
                    "line": line_idx,
                    "tag": tag,
                    "type": "odd_double_quotes",
                    "match": 'count(")==' + str(val.count('"')),
                    "context": val
                })

            # Check space before punctuation
            # e.g., "word ," or "word ."
            # Note: in definitions, LLA often had "if you are in the right ballpark , what you have guessed..."
            # where the head phrase is highlighted with spaces: "ballpark ,"
            m_sbp = re.findall(r'([A-Za-z0-9])\s+([,\.?!;:])', val)
            if m_sbp:
                for char, p in m_sbp:
                    # Only collect obvious errata (not ellipses)
                    if p in (",", ";", ":", "?", "!"):
                        results["space_before_punctuation"].append({
                            "line": line_idx,
                            "tag": tag,
                            "match": f"{char} {p}",
                            "context": val
                        })

            # Check phrases and defs structural anomalies
            if tag.startswith("PHRASE"):
                if val.endswith(",") or val.endswith("/"):
                    results["phrase_and_def_structural"].append({
                        "line": line_idx,
                        "tag": tag,
                        "type": "trailing_delim_in_phrase",
                        "phrase": val,
                        "context": line[:150]
                    })
            elif tag == "DEFINE":
                if len(val.strip().split()) <= 1:
                    results["phrase_and_def_structural"].append({
                        "line": line_idx,
                        "tag": tag,
                        "type": "one_word_definition",
                        "def": val,
                        "context": line[:150]
                    })
            elif tag.startswith("VARIANT"):
                if len(val.strip()) <= 1:
                    results["phrase_and_def_structural"].append({
                        "line": line_idx,
                        "tag": tag,
                        "type": "suspicious_short_variant",
                        "variant": val,
                        "context": line[:150]
                    })

            # Check spelling on words in examples and definitions
            if tag in ("DEFINE", "EXAMPLE", "GLOSS") or tag.startswith("EXAMPLE"):
                # Clean punctuation and find candidate words
                clean_words = re.findall(r"\b[A-Za-z]{4,}\b", val)
                unknowns = spell.unknown([w.lower() for w in clean_words])
                for unk in unknowns:
                    # filter out hyphenated or compound fragments, common proper names
                    if len(unk) >= 5 and not unk.endswith("ed") and not unk.endswith("ing"):
                        results["spelling_errors"].append({
                            "line": line_idx,
                            "tag": tag,
                            "word": unk,
                            "context": val
                        })

    print("\nScan completed!")
    print(f"Spacing & Contractions: {len(results['spacing_and_contractions'])}")
    print(f"Article Errors        : {len(results['article_errors'])}")
    print(f"Repeated Words        : {len(results['repeated_words'])}")
    print(f"Quote Mismatches      : {len(results['quote_mismatches'])}")
    print(f"Space Before Punct    : {len(results['space_before_punctuation'])}")
    print(f"Phrase/Def Structural : {len(results['phrase_and_def_structural'])}")
    print(f"Spelling Candidates   : {len(results['spelling_errors'])}")

    OUT_REPORT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_REPORT, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"Report written to {OUT_REPORT}")


if __name__ == "__main__":
    scan()
