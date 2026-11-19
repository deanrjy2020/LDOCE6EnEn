"""Script to scan extracted_lla.txt for English language, punctuation,
typographical, and grammatical issues.
"""

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent.parent
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"


def load_valid_words():
    # Build vocabulary from dictionary index if available
    vocab = set()
    idx_path = ROOT / "dictionary" / "index.json"
    if idx_path.is_file():
        with open(idx_path, "r", encoding="utf-8") as f:
            idx = json.load(f)
            for k in idx.keys():
                for w in re.findall(r"[A-Za-z]+", k.lower()):
                    vocab.add(w)
    return vocab


def analyze_extracted_lla():
    with open(LLA_PATH, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    print(f"Loaded {len(lines)} lines from {LLA_PATH}")

    # Issues collectors
    issues = {
        "apostrophe_space": [],
        "space_before_punct": [],
        "missing_space_after_punct": [],
        "repeated_words": [],
        "article_anomalies": [],
        "unmatched_parens": [],
        "unmatched_quotes": [],
        "unusual_chars": [],
        "fragment_or_truncated": [],
        "spelling_suspicious": [],
    }

    # 1. Regex patterns
    re_apostrophe_space = re.compile(r"\b([A-Za-z]+)'\s+([a-z]{1,2})\b")
    re_space_apostrophe = re.compile(r"\b([A-Za-z]+)\s+'([a-z]{1,2})\b")
    re_space_before_punct = re.compile(r"(\w)\s+([,\.?!;:])")
    re_missing_space = re.compile(r"\b([a-z]{3,})([,;:])([A-Za-z]{3,})\b")
    re_repeated = re.compile(r"\b([A-Za-z]{2,})\s+\1\b", re.IGNORECASE)

    # Valid repeated words in English
    allowed_doubles = {
        "that", "had", "can", "bye", "no", "so", "well", "knock", "ha",
        "dum", "chop", "hear", "very", "chug", "tick", "tock", "clack",
        "yum", "tut", "pooh", "pom", "yo", "hubba", "twenty"
    }

    # Articles
    re_a_vowel = re.compile(r"\b(a)\s+([aeiou][a-z]+)\b", re.IGNORECASE)
    re_an_consonant = re.compile(r"\b(an)\s+([bcdfghjklmnpqrstvwxyz][a-z]+)\b", re.IGNORECASE)

    # Known vowel sounds starting with consonant letter (e.g. hour, honest, heir, honor)
    vowel_sound_consonants = {"hour", "hours", "hourly", "honest", "honesty", "honestly", "honor", "honors", "honour", "honours", "honorable", "honourable", "heir", "heirs", "heiress", "herb", "herbs"}
    # Known consonant sounds starting with vowel letter (e.g. university, european, user, union, one, once, useful)
    consonant_sound_vowels = {
        "university", "universities", "universal", "uniform", "uniforms", "unique",
        "unit", "units", "united", "union", "unions", "unanimous", "unilateral",
        "user", "users", "use", "useful", "useless", "usual", "usually", "usurp",
        "utensil", "utensils", "utility", "utopia", "utopian", "european", "europeans",
        "euro", "euros", "euphemism", "eulogy", "euphoria", "one", "ones", "once",
        "one-way", "one-man", "one-off", "one-year", "one-time", "one-sided", "one-room",
        "one-third", "one-tenth", "one-day", "one-pound", "one-page"
    }

    total_tokens = 0
    word_freq = {}

    for line_idx, line in enumerate(lines):
        line_num = line_idx + 1
        parts = line.split("@@")
        topic = parts[0]

        # Scan each token value
        i = 1
        while i < len(parts):
            tag = parts[i]
            val = parts[i+1] if i + 1 < len(parts) else ""
            i += 2
            total_tokens += 1

            if not val:
                continue

            # Check contraction spacing
            m_apo = re_apostrophe_space.findall(val)
            if m_apo:
                for w1, w2 in m_apo:
                    issues["apostrophe_space"].append((line_num, tag, f"{w1}' {w2}", val))

            m_sp_apo = re_space_apostrophe.findall(val)
            if m_sp_apo:
                for w1, w2 in m_sp_apo:
                    issues["apostrophe_space"].append((line_num, tag, f"{w1} '{w2}", val))

            # Space before punct
            m_sp_p = re_space_before_punct.findall(val)
            if m_sp_p:
                # Filter out intentional glosses or math or ellipses
                for w, p in m_sp_p:
                    if p in (",", ";", ":", "?", "!"):
                        issues["space_before_punct"].append((line_num, tag, f"{w} {p}", val))

            # Missing space after punct
            m_ms = re_missing_space.findall(val)
            if m_ms:
                for w1, p, w2 in m_ms:
                    issues["missing_space_after_punct"].append((line_num, tag, f"{w1}{p}{w2}", val))

            # Repeated words
            m_rep = re_repeated.findall(val)
            if m_rep:
                for w in m_rep:
                    if w.lower() not in allowed_doubles:
                        issues["repeated_words"].append((line_num, tag, f"{w} {w}", val))

            # Article check
            m_av = re_a_vowel.findall(val)
            if m_av:
                for art, word in m_av:
                    w_lower = word.lower()
                    if w_lower not in consonant_sound_vowels and not w_lower.startswith(("u-", "one-", "euro")):
                        issues["article_anomalies"].append((line_num, tag, f"{art} {word}", val))

            m_ac = re_an_consonant.findall(val)
            if m_ac:
                for art, word in m_ac:
                    w_lower = word.lower()
                    if w_lower not in vowel_sound_consonants and not w_lower.startswith(("x-", "f-", "m-", "n-", "s-", "h-")):
                        issues["article_anomalies"].append((line_num, tag, f"{art} {word}", val))

            # Parens balance
            if val.count("(") != val.count(")"):
                issues["unmatched_parens"].append((line_num, tag, val))

            # Quotes balance
            if val.count('"') % 2 != 0:
                issues["unmatched_quotes"].append((line_num, tag, val))

            # Collect words for frequency
            for w in re.findall(r"\b[A-Za-z]+(?:'[A-Za-z]+)?\b", val):
                w_l = w.lower()
                word_freq[w_l] = word_freq.get(w_l, 0) + 1

    print(f"Total tokens inspected: {total_tokens}")
    print("\n--- Summary of preliminary issues ---")
    for k, v in issues.items():
        print(f"{k}: {len(v)}")

    # Print samples
    print("\n=== APOSTROPHE SPACING SAMPLES ===")
    for item in issues["apostrophe_space"][:10]:
        print(f"Line {item[0]} [{item[1]}]: '{item[2]}' in: {item[3]}")

    print("\n=== MISSING SPACE AFTER PUNCT SAMPLES ===")
    for item in issues["missing_space_after_punct"][:10]:
        print(f"Line {item[0]} [{item[1]}]: '{item[2]}' in: {item[3]}")

    print("\n=== REPEATED WORDS SAMPLES ===")
    for item in issues["repeated_words"][:15]:
        print(f"Line {item[0]} [{item[1]}]: '{item[2]}' in: {item[3]}")

    print("\n=== ARTICLE ANOMALIES SAMPLES ===")
    for item in issues["article_anomalies"][:15]:
        print(f"Line {item[0]} [{item[1]}]: '{item[2]}' in: {item[3]}")

    print("\n=== UNMATCHED PARENS ===")
    for item in issues["unmatched_parens"][:10]:
        print(f"Line {item[0]} [{item[1]}]: {item[2]}")

    print("\n=== UNMATCHED QUOTES ===")
    for item in issues["unmatched_quotes"][:10]:
        print(f"Line {item[0]} [{item[1]}]: {item[2]}")


if __name__ == "__main__":
    analyze_extracted_lla()
