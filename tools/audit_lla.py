"""Longman Language Activator (LLA) extraction audit tool.

Performs multi-layer structural, schema, syntax, and content anomaly checks
on extracted_lla.txt. Automatically links suspicious items to their exact
page in Longman Language Activator (2nd Edition, 2002) PDF.
"""

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent


def find_pdf_page(query: str, pages: dict[str, str]) -> tuple[str, str]:
    """Find the best matching PDF page and snippet for a given query."""
    clean_words = re.findall(r"\w+", query)
    if not clean_words:
        return "", ""

    # Try exact word sequence
    pattern_str = r"[^\w]+".join(re.escape(w) for w in clean_words[:6])
    try:
        pattern = re.compile(pattern_str, re.IGNORECASE)
    except Exception:
        return "", ""

    # Search dictionary body pages (11 to 1402) first, skipping front-matter
    for page_num in range(11, 1403):
        p_str = str(page_num)
        text = pages.get(p_str, "")
        m = pattern.search(text)
        if m:
            start = max(0, m.start() - 60)
            end = min(len(text), m.end() + 100)
            snippet = " ".join(text[start:end].split())
            return p_str, snippet

    # Fallback to Activator Index (pages 1403 to 1530)
    for page_num in range(1403, 1531):
        p_str = str(page_num)
        text = pages.get(p_str, "")
        m = pattern.search(text)
        if m:
            start = max(0, m.start() - 60)
            end = min(len(text), m.end() + 100)
            snippet = " ".join(text[start:end].split())
            return p_str, snippet

    return "", ""


def audit_extracted_file(
    file_path: Path,
    tsv_output: Path | None = None,
    pages_path: Path | None = None,
) -> dict:
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = [line.strip() for line in f if line.strip()]

    pdf_pages = {}
    if pages_path and pages_path.is_file():
        with open(pages_path, "r", encoding="utf-8") as pf:
            pdf_pages = json.load(pf)

    report = {
        "total_lines": len(lines),
        "total_phrases": 0,
        "total_definitions": 0,
        "total_forms": 0,
        "total_examples": 0,
        "total_glosses": 0,
        "total_variants": 0,
        "issues": {
            "html_tags": [],
            "html_entities": [],
            "empty_tokens": [],
            "trailing_or_leading_delim": [],
            "consecutive_delims": [],
            "bad_phrase_sequence": [],
            "bad_form_sequence": [],
            "bad_example_sequence": [],
            "unmatched_parens": [],
            "space_before_punct": [],
            "consecutive_spaces": [],
            "short_phrases": [],
            "suspicious_phrase_chars": [],
            "short_defs": [],
            "long_defs": [],
            "suspicious_variants": [],
            "orphaned_phrases": [],
        },
    }

    suspicious_rows = []

    html_tag_re = re.compile(r"<[^>]+>")
    html_entity_re = re.compile(r"&[a-zA-Z0-9#]+;")
    space_punct_re = re.compile(r"\s+([,\.\?!;:])")

    for line_idx, line in enumerate(lines):
        line_num = line_idx + 1

        if line.startswith("@@") or line.endswith("@@"):
            report["issues"]["trailing_or_leading_delim"].append((line_num, "Delimiter at boundary"))
            suspicious_rows.append((line_num, "FORMAT", "Delimiter at line boundary", line[:100], line[:50]))

        if "@@@@" in line:
            report["issues"]["consecutive_delims"].append((line_num, "Consecutive delimiters"))
            suspicious_rows.append((line_num, "FORMAT", "Consecutive delimiters", line[:100], line[:50]))

        parts = line.split("@@")
        topic = parts[0]

        phrase_counter = 0
        form_counter = 0
        ex_counter = 0
        current_phrase = ""

        if not topic.strip():
            suspicious_rows.append((line_num, "TOPIC", "Empty topic string", "", ""))
        if html_tag_re.search(topic):
            report["issues"]["html_tags"].append((line_num, "TOPIC", topic))
        if html_entity_re.search(topic):
            report["issues"]["html_entities"].append((line_num, "TOPIC", topic))

        phrase_has_content = False

        i = 1
        while i < len(parts):
            token = parts[i]
            val = parts[i + 1] if i + 1 < len(parts) else ""

            if not val.strip():
                report["issues"]["empty_tokens"].append((line_num, token))
                suspicious_rows.append((line_num, "EMPTY_VAL", f"Empty value for token {token}", f"Topic: {topic}", topic))

            if html_tag_re.search(val):
                report["issues"]["html_tags"].append((line_num, token, val))
                suspicious_rows.append((line_num, "HTML_TAG", f"HTML tag in {token}", val, val))

            if html_entity_re.search(val):
                report["issues"]["html_entities"].append((line_num, token, val))
                suspicious_rows.append((line_num, "HTML_ENTITY", f"HTML entity in {token}", val, val))

            if "  " in val:
                report["issues"]["consecutive_spaces"].append((line_num, token, val))

            m_punct = space_punct_re.search(val)
            if m_punct:
                report["issues"]["space_before_punct"].append((line_num, token, val))

            if token.startswith("PHRASE"):
                report["total_phrases"] += 1
                if current_phrase and not phrase_has_content:
                    report["issues"]["orphaned_phrases"].append((line_num, current_phrase))
                    suspicious_rows.append((line_num, "ORPHAN_PHRASE", f"Phrase with no def/form/example: {current_phrase}", topic, f"{topic} {current_phrase}"))

                current_phrase = val
                phrase_has_content = False
                expected = f"PHRASE{phrase_counter}"
                if token != expected:
                    report["issues"]["bad_phrase_sequence"].append((line_num, token, expected))
                    suspicious_rows.append((line_num, "SEQUENCE", f"Phrase sequence jump {token} vs {expected}", val, current_phrase))
                phrase_counter += 1
                form_counter = 0
                ex_counter = 0

                if len(val.strip()) <= 2 and val.strip() not in ("in", "on", "at", "by", "to", "up", "go", "do", "be", "no"):
                    report["issues"]["short_phrases"].append((line_num, val))
                    suspicious_rows.append((line_num, "SHORT_PHRASE", f"Very short phrase: {val}", topic, f"{topic} {val}"))

                if val.startswith("/") or val.endswith("/") or val.startswith(",") or val.endswith(","):
                    report["issues"]["suspicious_phrase_chars"].append((line_num, val))
                    suspicious_rows.append((line_num, "PHRASE_CHARS", f"Suspicious boundary in phrase: {val}", topic, f"{topic} {val}"))

            elif token == "DEFINE":
                report["total_definitions"] += 1
                phrase_has_content = True
                if len(val.strip()) < 5:
                    report["issues"]["short_defs"].append((line_num, val))
                    suspicious_rows.append((line_num, "SHORT_DEF", f"Short def: {val}", f"{topic} -> {current_phrase}", f"{current_phrase} {val}"))
                elif len(val.strip()) > 350:
                    report["issues"]["long_defs"].append((line_num, val))
                    suspicious_rows.append((line_num, "LONG_DEF", f"Very long def ({len(val)} chars)", f"{topic} -> {current_phrase}", val))

                if val.count("(") != val.count(")"):
                    report["issues"]["unmatched_parens"].append((line_num, token, val))
                    suspicious_rows.append((line_num, "PAREN_MISMATCH", f"Unmatched parens in {token}", val, val))

            elif token.startswith("THESPROPFORM"):
                report["total_forms"] += 1
                phrase_has_content = True
                expected = f"THESPROPFORM{form_counter}"
                if token != expected:
                    report["issues"]["bad_form_sequence"].append((line_num, token, expected))
                form_counter += 1
                ex_counter = 0

                if val.count("(") != val.count(")"):
                    report["issues"]["unmatched_parens"].append((line_num, token, val))
                    suspicious_rows.append((line_num, "PAREN_MISMATCH", f"Unmatched parens in {token}", val, val))

            elif token.startswith("EXAMPLE"):
                report["total_examples"] += 1
                phrase_has_content = True
                expected = f"EXAMPLE{ex_counter}"
                if token != expected:
                    report["issues"]["bad_example_sequence"].append((line_num, token, expected))
                ex_counter += 1

            elif token == "GLOSS":
                report["total_glosses"] += 1
                phrase_has_content = True
                if val.count("(") != val.count(")"):
                    report["issues"]["unmatched_parens"].append((line_num, token, val))
                    suspicious_rows.append((line_num, "PAREN_MISMATCH", f"Unmatched parens in {token}", val, val))

            elif token == "VARIANT":
                report["total_variants"] += 1
                phrase_has_content = True
                if len(val.strip()) <= 1 or val.endswith("/") or val.startswith("/"):
                    report["issues"]["suspicious_variants"].append((line_num, val))
                    suspicious_rows.append((line_num, "VARIANT", f"Suspicious variant: {val}", f"{topic} -> {current_phrase}", f"{current_phrase} {val}"))

            i += 2

        if current_phrase and not phrase_has_content:
            report["issues"]["orphaned_phrases"].append((line_num, current_phrase))
            suspicious_rows.append((line_num, "ORPHAN_PHRASE", f"Phrase with no def/form/example: {current_phrase}", topic, f"{topic} {current_phrase}"))

    # Write TSV if requested, matching PDF pages
    if tsv_output:
        tsv_output.parent.mkdir(parents=True, exist_ok=True)
        with open(tsv_output, "w", encoding="utf-8") as out:
            out.write("Line\tCategory\tIssue\tContext\tPDF_Page\tPDF_Snippet\n")
            for r in suspicious_rows:
                line_no, cat, issue, ctx, search_term = r
                pdf_page = ""
                pdf_snip = ""
                if pdf_pages and search_term:
                    pdf_page, pdf_snip = find_pdf_page(search_term, pdf_pages)
                    if not pdf_page and current_phrase:
                        pdf_page, pdf_snip = find_pdf_page(current_phrase, pdf_pages)

                clean_cols = [
                    str(line_no),
                    cat,
                    issue.replace("\t", " ").replace("\n", " "),
                    ctx.replace("\t", " ").replace("\n", " "),
                    pdf_page,
                    pdf_snip.replace("\t", " ").replace("\n", " "),
                ]
                out.write("\t".join(clean_cols) + "\n")

    return report


def main():
    parser = argparse.ArgumentParser(description="Audit extracted LLA file.")
    parser.add_argument(
        "--input", "-i",
        type=Path,
        default=ROOT / "build" / "LLA" / "extracted_lla.txt",
        help="Path to extracted_lla.txt",
    )
    parser.add_argument(
        "--json-output", "-j",
        type=Path,
        default=ROOT / "build" / "LLA" / "audit_report.json",
        help="Path to output JSON report",
    )
    parser.add_argument(
        "--tsv-output", "-t",
        type=Path,
        default=ROOT / "build" / "LLA" / "suspicious_items.tsv",
        help="Path to output suspicious items TSV",
    )
    parser.add_argument(
        "--pages", "-p",
        type=Path,
        default=ROOT / "build" / "LLA" / "pdf_pages.json",
        help="Path to pdf_pages.json",
    )

    args = parser.parse_args()
    report = audit_extracted_file(args.input, args.tsv_output, args.pages)

    summary = {
        "total_lines": report["total_lines"],
        "total_phrases": report["total_phrases"],
        "total_definitions": report["total_definitions"],
        "total_forms": report["total_forms"],
        "total_examples": report["total_examples"],
        "total_glosses": report["total_glosses"],
        "total_variants": report["total_variants"],
        "issue_counts": {k: len(v) for k, v in report["issues"].items()},
        "samples": {k: v[:5] for k, v in report["issues"].items() if v},
    }

    args.json_output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.json_output, "w", encoding="utf-8") as jf:
        json.dump(summary, jf, indent=2, ensure_ascii=False)

    print("=== LLA Extraction Audit Report ===")
    print(f"Total Lines (Topics): {report['total_lines']}")
    print(f"Total Phrases       : {report['total_phrases']}")
    print(f"Total Definitions   : {report['total_definitions']}")
    print(f"Total Prop Forms    : {report['total_forms']}")
    print(f"Total Examples      : {report['total_examples']}")
    print(f"Total Glosses       : {report['total_glosses']}")
    print(f"Total Variants      : {report['total_variants']}")
    print("--- Issue Counts ---")
    for k, cnt in summary["issue_counts"].items():
        print(f"  {k:26}: {cnt}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
