#!/usr/bin/env python3
"""Generate grammar pattern (<span class="propform">) jump cards and alias redirects."""

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_collocations as gc
import generate_lexical_units as glu
import generate_prep_collocations as gpc


def load_existing_keys(project_dir):
    """Load all keys from manifest, jump cards (including prep_collocations), and link files."""
    project_dir = Path(project_dir)
    base = gpc.load_existing_keys(project_dir)

    prep_cards = gc._read_txt_keys(project_dir / 'entries-jumps' / 'prep_collocations.txt')
    prep_links_map = gc._read_txt_links(project_dir / 'entries-links' / 'prep_collocation_links.txt')

    base['prep_cards'] = prep_cards
    base['prep_links'] = set(prep_links_map.keys())
    base['prep_links_map'] = prep_links_map
    return base


def _propform_key_filter(canonical):
    if gc.PLACEHOLDER_RE_SHORT.search(canonical) and len(canonical.split()) <= 3:
        return False
    if re.match(r'^[\'"\u2026.,;!? +]', canonical):
        return False
    return True


def scan_propforms(project_dir, only_keys=None):
    """Scan dictionary/entries/*.txt for <span class="propform"> spans."""
    return gc.scan_span_records(project_dir, 'propform', filter_fn=_propform_key_filter, only_keys=only_keys)


def build_cards_and_links(entries_by_key, existing):
    """Build jump cards and @@@LINK= redirects while avoiding @@@LINK= conflicts."""
    return gc.build_span_cards_and_links(
        entries_by_key,
        existing,
        span_class='propform',
        extra_forbidden_keys=('collo_cards', 'collo_links', 'prep_cards', 'prep_links'),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=ROOT / 'dictionary',
                        help='Path to dictionary source directory')
    parser.add_argument('--cards-out', type=Path,
                        default=ROOT / 'dictionary/entries-jumps/propforms.txt',
                        help='Output path for jump cards')
    parser.add_argument('--links-out', type=Path,
                        default=ROOT / 'dictionary/entries-links/propform_links.txt',
                        help='Output path for link redirects')
    parser.add_argument('--only-keys', nargs='+',
                        help='Restrict generation to specific canonical keys')
    parser.add_argument('--dry-run', action='store_true',
                        help='Print statistics without writing files')
    args = parser.parse_args()

    existing = load_existing_keys(args.project)
    entries_by_key = scan_propforms(args.project, only_keys=args.only_keys)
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
