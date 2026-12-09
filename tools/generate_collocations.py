#!/usr/bin/env python3
"""Generate collocations (<span class="collo">) standalone jump cards and alias redirects."""

import argparse
from collections import defaultdict
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_lexical_units as glu

PLACEHOLDER_RE_SHORT = re.compile(
    r"\b(?:somebody(?:'s)?|something(?:'s)?|someone(?:'s)?"
    r"|yourself|oneself|sb(?:'s)?|sth(?:'s)?)\b",
    re.IGNORECASE,
)


def _split_collo_inner(inner_html):
    """Split <span class="collo"> inner HTML into clean phrase text and trailing label spans."""
    labels = []
    text_parts = []
    pos = 0
    n = len(inner_html)
    while pos < n:
        lt = inner_html.find('<', pos)
        if lt == -1:
            text_parts.append(inner_html[pos:])
            break
        if lt > pos:
            text_parts.append(inner_html[pos:lt])
        if inner_html[lt:lt + 6] == '<span ' or inner_html[lt:lt + 5] == '<span>':
            span_html, end_pos = glu.extract_span_at(inner_html, lt)
            if span_html is None:
                pos = lt + 1
                continue
            m_cls = re.match(r'<span class="([^"]+)">', span_html)
            cls = m_cls.group(1).split()[0] if m_cls else ''
            if cls in glu.LABEL_CLASSES:
                if span_html.count(')') > span_html.count('(') and span_html.endswith(')</span>'):
                    span_html = span_html[:-len(')</span>')] + '</span>'
                labels.append(span_html)
            elif cls != 'neutral':
                # Non-label inline formatting span (e.g. object): keep its inner text
                inner_txt = re.sub(r'<[^>]+>', '', span_html)
                text_parts.append(inner_txt)
            pos = end_pos
        else:
            gt = inner_html.find('>', lt)
            pos = gt + 1 if gt != -1 else lt + 1

    raw_text = ' '.join(''.join(text_parts).split())
    # Strip stray unmatched leading/trailing ')' or '(' left by surrounding editorial parens
    if raw_text.count(')') > raw_text.count('(') and raw_text.endswith(')'):
        raw_text = raw_text[:-1].rstrip()
    if raw_text.count('(') > raw_text.count(')') and raw_text.startswith('('):
        raw_text = raw_text[1:].lstrip()
    return raw_text, ''.join(labels)


def _extract_collo_trailing(body_flat, start_pos):
    """Extract contiguous label spans and optional trailing gloss/def span after <span class="collo">."""
    pos = start_pos
    labels = []
    n = len(body_flat)
    while pos < n:
        while pos < n and body_flat[pos] == ' ':
            pos += 1
        m_cls = re.match(r'<span class="([^"]+)">', body_flat[pos:])
        if not m_cls:
            break
        cls = m_cls.group(1).split()[0]
        if cls in glu.LABEL_CLASSES:
            span_html, pos = glu.extract_span_at(body_flat, pos)
            if span_html is None:
                break
            if span_html.count(')') > span_html.count('(') and span_html.endswith(')</span>'):
                span_html = span_html[:-len(')</span>')] + '</span>'
            labels.append(span_html)
        else:
            break

    gloss_html = ''
    while pos < n and body_flat[pos] == ' ':
        pos += 1
    m_next = re.match(r'<span class="([^"]+)">', body_flat[pos:])
    if m_next:
        next_cls = m_next.group(1).split()[0]
        if next_cls in {'gloss', 'def'}:
            span_html, _ = glu.extract_span_at(body_flat, pos)
            if span_html:
                gloss_html = span_html

    return ''.join(labels), gloss_html


_SENSE_CONTAINERS = {'subsense', 'sense', 'phrvbentry'}
_BOX_BOUNDARIES = {'collobox', 'thesbox', 'usagebox', 'grambox', 'f2nbox'}


def _find_direct_def(container_html, subsense_fallback=True):
    """Return the first <span class="def">...</span> at depth 1 inside container_html.

    If no def sits directly inside the container, also look inside an
    enclosing <span class="subsense"> at depth 1 and return the first def
    there (depth 2 via subsense only), unless subsense_fallback is False.
    This is the sense-3 pattern in stop ("not move"): the def lives inside
    the sense's single subsense span, so a depth-1-only search finds nothing
    and the card shows no definition.  Defs are never taken from any other
    depth-2 span, so a following sense's def cannot leak in.
    """
    gt = container_html.find('>')
    if gt == -1:
        return ''
    depth = 1
    i = gt + 1
    n = len(container_html)
    first_subsense = None
    while i < n and depth > 0:
        if container_html[i:i + 6] == '<span ' or container_html[i:i + 5] == '<span>':
            if depth == 1 and container_html.startswith('<span class="def">', i):
                span_html, _ = glu.extract_span_at(container_html, i)
                return span_html or ''
            if depth == 1 and first_subsense is None and (
                container_html.startswith('<span class="subsense">', i)
                or container_html.startswith('<span class="subsense ', i)
            ):
                span_html, _ = glu.extract_span_at(container_html, i)
                if span_html:
                    first_subsense = span_html
            depth += 1
            i += 5
        elif container_html[i:i + 7] == '</span>':
            depth -= 1
            i += 7
        else:
            i += 1
    if first_subsense is not None and subsense_fallback:
        # The subsense span itself holds its def at depth 1.
        return _find_direct_def(first_subsense)
    return ''


def _nearest_preceding_subsense_def(container_html, container_start, pos):
    """Def of the subsense span starting nearest before pos, or ''.

    A sense whose defs all live in subsenses (wipe sense 1 has a) and b))
    cannot be served by the first subsense alone: a propform sitting after
    subsense b) belongs to b)'s def, not a)'s.  The subsense that starts
    nearest before the span position is the one the span belongs to.
    """
    starts = [m.start() for m in re.finditer(r'<span class="subsense(?:\s+[^"]*)?">', container_html)]
    preceding = [s for s in starts if container_start + s < pos]
    if not preceding:
        return ''
    sub_html, _ = glu.extract_span_at(container_html, preceding[-1])
    if not sub_html:
        return ''
    return _find_direct_def(sub_html)


def _extract_enclosing_def(body_flat, pos):
    """Walk enclosing span ancestors of pos to find the nearest sense/subsense/phrvbentry def."""
    depth = 0
    i = pos - 1
    while i >= 0:
        lt = body_flat.rfind('<', 0, i + 1)
        if lt == -1:
            break
        if body_flat.startswith('</span>', lt):
            depth += 1
        elif body_flat.startswith('<span ', lt) or body_flat.startswith('<span>', lt):
            if depth == 0:
                m_cls = re.match(r'<span class="([^"]+)">', body_flat[lt:])
                cls = m_cls.group(1).split()[0] if m_cls else ''
                if cls in _BOX_BOUNDARIES:
                    return ''
                if cls in _SENSE_CONTAINERS:
                    span_html, _ = glu.extract_span_at(body_flat, lt)
                    if span_html:
                        if cls == 'sense':
                            # Direct def first; then the subsense starting
                            # nearest before pos (wipe sense 1b, not 1a);
                            # then the first subsense as a last resort.
                            def_html = _find_direct_def(span_html, subsense_fallback=False)
                            if def_html:
                                return def_html
                            def_html = _nearest_preceding_subsense_def(span_html, lt, pos)
                            if def_html:
                                return def_html
                        def_html = _find_direct_def(span_html)
                        if def_html:
                            return def_html
            else:
                depth -= 1
        i = lt - 1
    return ''


def _read_txt_keys(path):
    """Read record keys from an entries-jumps or entries-links TXT file."""
    keys = set()
    if path.is_file():
        for rec in path.read_text(encoding='utf-8').split('</>\n'):
            if rec.strip():
                keys.add(rec.split('\n', 1)[0].strip())
    return keys


def _read_txt_links(path):
    """Read alias -> target mapping from an entries-links TXT file."""
    mapping = {}
    if path.is_file():
        for rec in path.read_text(encoding='utf-8').split('</>\n'):
            if rec.strip():
                k, v = rec.split('\n', 1)
                mapping[k.strip()] = v.replace('@@@LINK=', '').strip()
    return mapping


def load_existing_keys(project_dir):
    """Load all keys from manifest, jump cards, and existing link files."""
    project_dir = Path(project_dir)
    base = glu.load_existing_keys(project_dir)

    lu_cards = _read_txt_keys(project_dir / 'entries-jumps' / 'lexical_units.txt')
    lu_links_map = _read_txt_links(project_dir / 'entries-links' / 'lexical_unit_links.txt')
    var_links_map = _read_txt_links(project_dir / 'entries-links' / 'spelling_variant_links.txt')

    base['lu_cards'] = lu_cards
    base['lu_links'] = set(lu_links_map.keys())
    base['lu_links_map'] = lu_links_map
    base['var_links_map'] = var_links_map
    return base


# Keep the shorter collocation card keys and generate aliases from the full source phrase.
_COLLOCATION_CARD_KEYS = {
    'anything/something/nothing special': 'anything/nothing special',
    'say nothing/anything/something about': 'say nothing/anything about',
    'something/anything/nothing suspicious': 'anything/nothing suspicious',
    'something/nothing/anything happens': 'nothing/anything happens',
}


def scan_span_records(project_dir, span_class, filter_fn=None, only_keys=None):
    """Scan dictionary/entries/*.txt for <span class="{span_class}"> spans."""
    entries_dir = Path(project_dir) / 'entries'
    if not entries_dir.is_dir():
        raise FileNotFoundError(f'Missing entries directory: {entries_dir}')

    tag_prefix = f'<span class="{span_class}">'
    tag_len = len(tag_prefix)
    entries_by_key = defaultdict(list)
    only_set = set(only_keys) if only_keys else None

    for shard in sorted(entries_dir.glob('*.txt')):
        content = shard.read_text(encoding='utf-8')
        if tag_prefix not in content:
            continue
        for rec in content.split('</>\n'):
            if tag_prefix not in rec:
                continue
            lines = rec.strip().split('\n', 1)
            if len(lines) < 2:
                continue
            host = lines[0].strip()
            body_flat = lines[1].replace('\n', '')

            # Precompute anchor positions for fast nearest-preceding-anchor lookup
            anchors = [(m.start(), m.group(1)) for m in re.finditer(r'<a name="([^"]+)"></a>', body_flat)]
            a_idx = 0

            idx = 0
            while True:
                pos = body_flat.find(tag_prefix, idx)
                if pos == -1:
                    break
                span_html, end_pos = glu.extract_span_at(body_flat, pos)
                if span_html is None:
                    idx = pos + tag_len
                    continue
                idx = end_pos

                while a_idx + 1 < len(anchors) and anchors[a_idx + 1][0] < pos:
                    a_idx += 1
                anchor = anchors[a_idx][1] if anchors and anchors[a_idx][0] < pos else ''

                inner = span_html[tag_len:-len('</span>')]
                raw_text, inner_labels = _split_collo_inner(inner)
                if not raw_text:
                    continue

                seed_with_parens = glu.normalize_without_placeholders(raw_text)
                canonical = glu.to_canonical_key(raw_text)
                if span_class == 'collo':
                    canonical = _COLLOCATION_CARD_KEYS.get(canonical, canonical)
                if not canonical or len(canonical.split()) < 2:
                    continue
                if filter_fn is not None and not filter_fn(canonical):
                    continue
                if only_set is not None and raw_text not in only_set and canonical not in only_set:
                    continue

                trailing_labels, gloss_html = _extract_collo_trailing(body_flat, end_pos)
                if not gloss_html:
                    gloss_html = _extract_enclosing_def(body_flat, pos)
                entries_by_key[canonical].append({
                    'host': host,
                    'anchor': anchor,
                    'canonical': canonical,
                    'seed_with_parens': seed_with_parens,
                    'raw_text': raw_text,
                    'labels_html': inner_labels + trailing_labels,
                    'gloss_html': gloss_html,
                })

    return entries_by_key


def _collo_key_filter(canonical):
    """Filter out placeholder-only short keys and leading-punctuation fragments."""
    if PLACEHOLDER_RE_SHORT.search(canonical) and len(canonical.split()) <= 3:
        return False
    if re.match(r'^[\'"\u2026.,;!? ]', canonical):
        return False
    return True


def scan_collocations(project_dir, only_keys=None):
    """Scan dictionary/entries/*.txt for <span class="collo"> spans."""
    return scan_span_records(project_dir, 'collo', filter_fn=_collo_key_filter, only_keys=only_keys)


def build_span_cards_and_links(
    entries_by_key,
    existing,
    span_class='collo',
    extra_forbidden_keys=(),
):
    """Build jump cards and @@@LINK= redirects while avoiding @@@LINK= conflicts."""
    forbidden_card_cf = {k.casefold() for k in existing['var_links']}
    forbidden_link_keys = (
        existing['manifest']
        | existing['var_links']
        | existing['pv_cards']
        | existing['pv_links']
        | existing['lu_cards']
        | existing['lu_links']
    )
    for extra_key in extra_forbidden_keys:
        forbidden_link_keys = forbidden_link_keys | existing.get(extra_key, set())
    forbidden_link_cf = {k.casefold() for k in forbidden_link_keys}

    card_items = defaultdict(list)
    skipped_canonical = []

    for canonical, items in sorted(entries_by_key.items()):
        canon_cf = canonical.casefold()
        if canon_cf in forbidden_card_cf:
            skipped_canonical.append(canonical)
            continue
        by_anchor = defaultdict(list)
        no_anchor = []
        for item in items:
            if item['anchor']:
                by_anchor[item['anchor']].append(item)
            else:
                no_anchor.append(item)
        deduped = [glu._pick_preferred_anchor_owner(canonical, grp) for grp in by_anchor.values()]
        deduped.extend(no_anchor)
        for item in deduped:
            if not any(
                x['host'] == item['host']
                and x['anchor'] == item['anchor']
                and x['raw_text'] == item['raw_text']
                for x in card_items[canonical]
            ):
                card_items[canonical].append(item)

    coverage = existing.get('phrasal_coverage')
    cards = {}
    for canonical, items in sorted(card_items.items()):
        lines = ['<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css"><div class="entry"><div class="phrvbref">']
        for item in items:
            host = item['host']
            anchor = item['anchor']
            if coverage and coverage.covers(canonical, host, anchor):
                continue
            raw_text = item['raw_text']
            labels_html = item['labels_html']
            gloss_html = item['gloss_html']
            href = f'entry://{host}#{anchor}' if anchor else f'entry://{host}'
            gloss_suffix = (
                f'<span class="neutral"> — </span>{gloss_html}'
                if gloss_html and not gloss_html.startswith('<span class="gloss">')
                else (f' {gloss_html}' if gloss_html else '')
            )
            lines.append(
                f'<div class="refline"><span class="crossref"><span class="neutral">➔ </span>'
                f'<a href="{href}"><span class="{span_class}">{raw_text}</span>{labels_html}'
                f'<span class="neutral"> at </span><span class="refhwd">{host}</span></a></span>'
                f'{gloss_suffix}</div>'
            )
        if len(lines) == 1:
            continue
        lines.append('</div></div>')
        cards[canonical] = '\n'.join(lines)

    cards_cf = {k.casefold() for k in cards}
    links = {}
    links_cf = set()
    skipped_aliases = []
    for canonical, items in sorted(card_items.items()):
        for item in items:
            for alias in glu.generate_aliases(canonical, item['seed_with_parens']):
                alias_cf = alias.casefold()
                if alias_cf in cards_cf or alias_cf in forbidden_link_cf:
                    skipped_aliases.append((alias, canonical))
                    continue
                if alias_cf in links_cf:
                    continue
                links[alias] = canonical
                links_cf.add(alias_cf)

    stats = {
        'cards': len(cards),
        'links': len(links),
        'skipped_canonical': len(skipped_canonical),
        'skipped_aliases': len(skipped_aliases),
        'skipped_canonical_keys': skipped_canonical,
    }
    return cards, links, stats


def build_cards_and_links(entries_by_key, existing):
    """Build jump cards and @@@LINK= redirects while avoiding @@@LINK= conflicts."""
    return build_span_cards_and_links(entries_by_key, existing, span_class='collo')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=ROOT / 'dictionary',
                        help='Path to dictionary source directory')
    parser.add_argument('--cards-out', type=Path,
                        default=ROOT / 'dictionary/entries-jumps/collocations.txt',
                        help='Output path for jump cards')
    parser.add_argument('--links-out', type=Path,
                        default=ROOT / 'dictionary/entries-links/collocation_links.txt',
                        help='Output path for link redirects')
    parser.add_argument('--only-keys', nargs='+',
                        help='Restrict generation to specific canonical collocation keys')
    parser.add_argument('--dry-run', action='store_true',
                        help='Print statistics without writing files')
    args = parser.parse_args()

    existing = load_existing_keys(args.project)
    entries_by_key = scan_collocations(args.project, only_keys=args.only_keys)
    cards, links, stats = build_cards_and_links(entries_by_key, existing)

    print(
        f"Stats: cards={stats['cards']}, links={stats['links']}, "
        f"skipped_canonical={stats['skipped_canonical']}, skipped_aliases={stats['skipped_aliases']}"
    )
    if stats['skipped_canonical_keys']:
        print('Skipped canonical:', stats['skipped_canonical_keys'])
    if args.dry_run:
        return
    glu.write_outputs(cards, links, args.cards_out, args.links_out)


if __name__ == '__main__':
    main()
