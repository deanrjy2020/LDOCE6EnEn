"""Tool to find LLA topics, phrases, or text in Longman Language Activator PDF.

Reads build/LLA/pdf_pages.json and searches for matches, returning page number,
context, and snippet for manual or automated cross-verification.
"""

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent


def find_in_pdf(query: str, pages_path: Path, max_results: int = 3) -> list[dict]:
    if not pages_path.is_file():
        print(f"Error: PDF pages file not found: {pages_path}", file=sys.stderr)
        return []

    with open(pages_path, "r", encoding="utf-8") as f:
        pages = json.load(f)

    clean_query = query.strip()
    # Normalize spaces
    clean_query = " ".join(clean_query.split())

    # Build regex allowing flexible whitespace, punctuation, and linebreaks between words
    clean_words = re.findall(r"\w+", clean_query)
    if not clean_words:
        return []
    pattern_str = r"[^\w]+".join(re.escape(w) for w in clean_words)
    pattern = re.compile(pattern_str, re.IGNORECASE)

    results = []
    # Search dictionary body pages (11 to 1402) first, then index
    page_order = [str(p) for p in range(11, 1403)] + [str(p) for p in range(1403, 1531)]
    for page_no in page_order:
        text = pages.get(page_no, "")
        for m in pattern.finditer(text):
            start = max(0, m.start() - 150)
            end = min(len(text), m.end() + 250)
            snippet = text[start:end].strip()
            results.append({
                "page": page_no,
                "match_start": m.start(),
                "snippet": snippet,
            })
            if len(results) >= max_results:
                break
        if len(results) >= max_results:
            break

    return results


def main():
    parser = argparse.ArgumentParser(description="Find text in LLA PDF pages.")
    parser.add_argument("query", help="Text, phrase, or topic to search")
    parser.add_argument(
        "--pages", "-p",
        type=Path,
        default=ROOT / "build" / "LLA" / "pdf_pages.json",
        help="Path to pdf_pages.json",
    )
    parser.add_argument("--max", "-m", type=int, default=3, help="Max results")

    args = parser.parse_args()
    results = find_in_pdf(args.query, args.pages, args.max)

    if not results:
        print(f"No matches found for: {args.query}")
        return 1

    print(f"Found {len(results)} match(es) for '{args.query}':\n")
    for r in results:
        print(f"--- [PDF Page {r['page']}] ---")
        print(r["snippet"])
        print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
