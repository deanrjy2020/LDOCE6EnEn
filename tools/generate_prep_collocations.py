#!/usr/bin/env python3
"""Generate preposition collocation (<span class="propformprep">) jump cards and alias redirects."""

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_collocations as gc
import generate_lexical_units as glu


def load_existing_keys(project_dir):
    """Load all keys from manifest, jump cards (including collocations), and link files."""
    project_dir = Path(project_dir)
    base = gc.load_existing_keys(project_dir)

    collo_cards = gc._read_txt_keys(project_dir / 'entries-jumps' / 'collocations.txt')
    collo_links_map = gc._read_txt_links(project_dir / 'entries-links' / 'collocation_links.txt')

    base['collo_cards'] = collo_cards
    base['collo_links'] = set(collo_links_map.keys())
    base['collo_links_map'] = collo_links_map
    return base


def scan_prep_collocations(project_dir, only_keys=None):
    """Scan dictionary/entries/*.txt for <span class="propformprep"> spans."""
    return gc.scan_span_records(project_dir, 'propformprep', only_keys=only_keys)


def build_cards_and_links(entries_by_key, existing):
    """Build jump cards and @@@LINK= redirects while avoiding @@@LINK= conflicts."""
    return gc.build_span_cards_and_links(
        entries_by_key,
        existing,
        span_class='propformprep',
        extra_forbidden_keys=('collo_cards', 'collo_links'),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=ROOT / 'dictionary',
                        help='Path to dictionary source directory')
    parser.add_argument('--cards-out', type=Path,
                        default=ROOT / 'dictionary/entries-jumps/prep_collocations.txt',
                        help='Output path for jump cards')
    parser.add_argument('--links-out', type=Path,
                        default=ROOT / 'dictionary/entries-links/prep_collocation_links.txt',
                        help='Output path for link redirects')
    parser.add_argument('--only-keys', nargs='+',
                        help='Restrict generation to specific canonical keys')
    parser.add_argument('--dry-run', action='store_true',
                        help='Print statistics without writing files')
    args = parser.parse_args()

    existing = load_existing_keys(args.project)
    entries_by_key = scan_prep_collocations(args.project, only_keys=args.only_keys)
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
