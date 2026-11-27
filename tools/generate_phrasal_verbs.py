#!/usr/bin/env python3
"""Generate phrasal verbs standalone jump cards and alias redirects."""

import argparse
from collections import defaultdict
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

# Shared cleaning logic from generate_lexical_units
sys.path.insert(0, str(ROOT / 'tools'))
import generate_lexical_units as glu


def extract_phrvbhwd(snippet):
    idx = snippet.find('<span class="phrvbhwd">')
    if idx == -1:
        return None
    start = idx + len('<span class="phrvbhwd">')
    depth = 1
    i = start
    while i < len(snippet) and depth > 0:
        if snippet[i:i+6] == '<span ' or snippet[i:i+5] == '<span>':
            depth += 1
            i += 5
        elif snippet[i:i+7] == '</span>':
            depth -= 1
            if depth == 0:
                return snippet[start:i]
            i += 7
        else:
            i += 1
    return None


def extract_entryhead(snippet):
    idx = snippet.find('<span class="entryhead">')
    if idx == -1:
        return None
    start = idx + len('<span class="entryhead">')
    depth = 1
    i = start
    while i < len(snippet) and depth > 0:
        if snippet[i:i+6] == '<span ' or snippet[i:i+5] == '<span>':
            depth += 1
            i += 5
        elif snippet[i:i+7] == '</span>':
            depth -= 1
            if depth == 0:
                return snippet[idx:i+7]
            i += 7
        else:
            i += 1
    return None


def clean_hwd_to_keys(raw):
    """Clean a raw phrvbhwd span to (canonical, paren_aliases, slash_aliases).

    Uses the shared normalize_without_placeholders / to_canonical_key logic from
    generate_lexical_units (Feature 2/3/5 unified cleaning spec):
      Step 1 — unconditional: strip ↔, '...', etc, !/?, collapse slash whitespace.
      Step 2 — conditional placeholder strip: remove sb/sth/yourself/… words;
               fall back to step-1 result if fewer than 2 words remain.
    canonical    — step-2 result with () stripped (to_canonical_key).
    seed         — step-2 result retaining () for paren/slash alias expansion.
    paren_aliases — without-opt variants from () expansion (excluding canonical).
    slash_aliases — slash-split variants (may equal an existing card key → merge).
    """
    # Strip HTML: remove object spans first, then all remaining tags
    text = re.sub(r'<span class="object">.*?</span>', '', raw, flags=re.DOTALL)
    text = re.sub(r'<[^>]+>', '', text)

    # Unified cleaning (shared with Lexical Units and Collocations)
    seed = glu.normalize_without_placeholders(text)   # step-1 + step-2, keeps ()
    canonical = glu.to_canonical_key(text)             # seed with () stripped

    # Paren aliases: expand optional (...) → with-opt already is canonical;
    # collect without-opt variants from seed.
    paren_aliases = []
    for variant in glu.expand_parens(seed):
        v_canon = re.sub(r'[()]', '', variant)
        v_canon = ' '.join(v_canon.split()).strip(' /')
        if v_canon and v_canon != canonical:
            paren_aliases.append(v_canon)

    # Use the same reviewed slash groups as the other indexes.
    slash_aliases = []
    if '/' in canonical:
        slash_aliases = glu.generate_aliases(canonical, seed)

    return canonical, paren_aliases, slash_aliases


def scan_phrasal_verbs(project_dir):
    entries_dir = Path(project_dir) / 'entries'
    if not entries_dir.is_dir():
        raise FileNotFoundError(f'Missing entries directory: {entries_dir}')

    shards = sorted(entries_dir.glob('*.txt'))
    entries_by_key = defaultdict(list)

    for shard in shards:
        content = shard.read_text(encoding='utf-8')
        for rec in content.split('</>\n'):
            if 'class="phrvbentry"' not in rec:
                continue
            lines = rec.strip().split('\n', 1)
            host = lines[0].strip()
            body = lines[1]

            parts = re.split(r'<span class="phrvbentry">', body)
            for p in parts[1:]:
                raw_hwd = extract_phrvbhwd(p)
                if not raw_hwd:
                    continue
                # Skip crossref-only stubs: no definition, body is just a tail cross-reference.
                # These are BrE/AmE spelling redirects within the entry (e.g. "bring round" -> "bring around/round")
                # and are NOT independent phrasal verbs.
                if '<span class="def">' not in p and '<span class="tail">' in p:
                    continue
                entryhead = extract_entryhead(p)
                m_anc = re.search(r'<a name="([^"]+)"></a>', p)
                anchor = m_anc.group(1) if m_anc else ''
                can_key, aliases, slash_aliases = clean_hwd_to_keys(raw_hwd)
                if not can_key:
                    continue

                entries_by_key[can_key].append({
                    'host': host,
                    'anchor': anchor,
                    'entryhead': entryhead,
                    'raw_hwd': raw_hwd,
                    'aliases': aliases,
                    'slash_aliases': slash_aliases,
                })

    # Filter out derivative duplicates where host is not base verb (e.g. ascribable vs ascribe)
    filtered_entries = defaultdict(list)
    for can_key, items in entries_by_key.items():
        tokens = can_key.split()
        if not tokens:
            continue
        head_verb = tokens[0].lower()
        has_exact = any(item['host'].lower() == head_verb for item in items)
        if has_exact:
            filtered_entries[can_key] = [item for item in items if item['host'].lower() == head_verb]
        else:
            filtered_entries[can_key] = items

    return filtered_entries


def generate_records(filtered_entries, forbidden_link_keys=None):
    card_items = defaultdict(list)
    for can_key, items in filtered_entries.items():
        for item in items:
            if item not in card_items[can_key]:
                card_items[can_key].append(item)

    # Merge entries whose alias or slash variant matches an existing card key
    for can_key, items in filtered_entries.items():
        for item in items:
            for a in item['aliases'] + item['slash_aliases']:
                if a != can_key and a in filtered_entries:
                    if not any(x['anchor'] == item['anchor'] and x['host'] == item['host'] for x in card_items[a]):
                        card_items[a].append(item)

    cards = {}
    links = {}

    for can_key, items in sorted(card_items.items()):
        card_lines = ['<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css"><div class="entry"><div class="phrvbref">']
        for item in items:
            host = item['host']
            anchor = item['anchor']
            entryhead = item['entryhead']
            href = f"entry://{host}#{anchor}" if anchor else f"entry://{host}"
            card_lines.append(f'<div class="refline"><span class="crossref"><span class="neutral">➔ </span><a href="{href}">{entryhead}<span class="neutral"> at </span><span class="refhwd">{host}</span></a></span></div>')
        card_lines.append('</div></div>')
        cards[can_key] = '\n'.join(card_lines)

    cards_cf = {k.casefold() for k in cards}
    forbidden_cf = {k.casefold() for k in (forbidden_link_keys or ())}
    links_cf = {}

    for can_key, items in sorted(filtered_entries.items()):
        for item in items:
            for a in item['aliases']:
                a_cf = a.casefold()
                if a != can_key and a_cf not in cards_cf and a_cf not in forbidden_cf:
                    if a_cf in links_cf and links_cf[a_cf] != can_key:
                        print(f"Warning: alias '{a}' collision: existing '{links_cf[a_cf]}' overwritten by '{can_key}'", file=sys.stderr)
                    links[a] = can_key
                    links_cf[a_cf] = can_key
            for s in item['slash_aliases']:
                s_cf = s.casefold()
                if s != can_key and s_cf not in cards_cf and s_cf not in forbidden_cf:
                    if s_cf in links_cf and links_cf[s_cf] != can_key:
                        print(f"Warning: slash alias '{s}' collision: existing '{links_cf[s_cf]}' overwritten by '{can_key}'", file=sys.stderr)
                    links[s] = can_key
                    links_cf[s_cf] = can_key

    return cards, links


def write_outputs(cards, links, cards_path, links_path):
    cards_path = Path(cards_path)
    links_path = Path(links_path)

    cards_path.parent.mkdir(parents=True, exist_ok=True)
    links_path.parent.mkdir(parents=True, exist_ok=True)

    cards_text = '\n'.join(f"{k}\n{v}\n</>" for k, v in sorted(cards.items(), key=lambda x: x[0].casefold())) + '\n'
    links_text = '\n'.join(f"{k}\n@@@LINK={v}\n</>" for k, v in sorted(links.items(), key=lambda x: x[0].casefold())) + '\n'

    cards_path.write_text(cards_text, encoding='utf-8')
    links_path.write_text(links_text, encoding='utf-8')
    print(f"Wrote {len(cards)} jump cards to {cards_path}")
    print(f"Wrote {len(links)} link redirects to {links_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=ROOT / 'dictionary',
                        help='Path to dictionary source directory')
    parser.add_argument('--cards-out', type=Path,
                        default=ROOT / 'dictionary/entries-jumps/phrasal_verbs.txt',
                        help='Output path for jump cards')
    parser.add_argument('--links-out', type=Path,
                        default=ROOT / 'dictionary/entries-links/phrasal_verb_links.txt',
                        help='Output path for link redirects')
    args = parser.parse_args()

    existing = glu.load_existing_keys(args.project)
    forbidden = existing['manifest'] | existing['var_links']
    filtered_entries = scan_phrasal_verbs(args.project)
    cards, links = generate_records(filtered_entries, forbidden_link_keys=forbidden)
    write_outputs(cards, links, args.cards_out, args.links_out)


if __name__ == '__main__':
    main()
