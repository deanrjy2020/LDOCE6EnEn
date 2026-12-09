"""Audit and repair slash lookup paths without regenerating dictionary bodies.

Only replace aliases attributable to the old expansion. Preserve unrelated manual
aliases and move an existing refline verbatim when its erroneous redirect goes away.
"""
import argparse
from collections import defaultdict
from html import escape
import json
from pathlib import Path
import re

import generate_lexical_units as glu
from lookup_keys import lookup_key
from phrasal_coverage import PhrasalCoverage, drop_newly_covered_rows

LINK_FILES = {
    'phrasal_verbs.txt': 'phrasal_verb_links.txt',
    'lexical_units.txt': 'lexical_unit_links.txt',
    'collocations.txt': 'collocation_links.txt',
    'prep_collocations.txt': 'prep_collocation_links.txt',
    'propforms.txt': 'propform_links.txt',
}
HEADER = '<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css"><div class="entry"><div class="phrvbref">\n'
FOOTER = '</div></div>\n'
COLLISION_CARDS = 'lookup_collisions.txt'


def read_records(path):
    text = path.read_bytes().decode('utf-8')
    text = text.replace('\r\n', '\n')
    if '\r' in text:
        raise ValueError(f'Unexpected bare CR: {path}')
    records = {}
    for record in text.split('</>\n'):
        if not record:
            continue
        key, body = record.split('\n', 1)
        if key in records:
            raise ValueError(f'Duplicate key in {path}: {key}')
        records[key] = body
    return records


def encode_records(records):
    return ''.join(key + '\n' + body + '</>\n'
                   for key, body in sorted(records.items(), key=lambda item: item[0].casefold())).encode('utf-8')


def references(jumps):
    rows = []
    for filename, records in jumps.items():
        if filename == COLLISION_CARDS:
            continue
        for key, body in records.items():
            for line in body.splitlines(keepends=True):
                if not line.startswith('<div class="refline">'):
                    continue
                match = re.search(r'<span class="(lexunit|collo|propformprep|propform|phrvbhwd)">', line)
                if not match:
                    continue
                span, _ = glu.extract_span_at(line, match.start())
                if match.group(1) == 'phrvbhwd':
                    span = re.sub(r'<span class="object">.*?</span>', '', span)
                raw = re.sub('<[^>]+>', '', span)
                seed = glu.normalize_without_placeholders(raw)
                canonical = glu.to_canonical_key(raw)
                old = set(glu._legacy_generate_aliases(canonical, seed))
                if match.group(1) == 'phrvbhwd' and '/' in canonical:
                    # The original phrasal-verb generator only copied the first prefix.
                    parts = canonical.split('/')
                    prefix = ' '.join(parts[0].split()[:-1])
                    old.update([parts[0], *[' '.join((prefix, part)).strip() for part in parts[1:]]])
                old = {glu.strip_key_parentheses(alias) for alias in old} - {canonical, ''}
                new = set(glu.generate_aliases(canonical, seed))
                rows.append(dict(file=filename, card=key, raw=raw, seed=seed,
                                 canonical=canonical, line=line, old=old, new=new))
    return rows


def add_references(records, key, lines):
    body = records.get(key, HEADER + FOOTER)
    assert body.endswith(FOOTER)
    seen = set(body.splitlines(keepends=True))
    records[key] = body.removesuffix(FOOTER) + ''.join(
        line for line in dict.fromkeys(lines) if line not in seen
    ) + FOOTER


def separate_shared_aliases(jumps, links, rows):
    """Give independent entries a card at the shared query, not at another phrase."""
    redirects = {alias.casefold(): body.removeprefix('@@@LINK=').rstrip('\n').casefold()
                 for records in links.values() for alias, body in records.items()}
    by_card = defaultdict(list)
    for row in rows:
        by_card[row['card'].casefold()].append(row)
    independent = {
        card for card, refs in by_card.items()
        if any(ref['canonical'].casefold() == card
               or redirects.get(ref['canonical'].casefold()) != card for ref in refs)
    }

    moved = []
    for row in rows:
        alias = row['canonical'].casefold()
        card = row['card'].casefold()
        if alias == card or card not in independent or redirects.get(alias) != card:
            continue
        records = jumps[row['file']]
        old_key = row['card']
        body = records[old_key].replace(row['line'], '', 1)
        if '<div class="refline">' in body:
            records[old_key] = body
        else:
            del records[old_key]
        key = row['canonical']
        add_references(records, key, [row['line']])
        row['card'] = key
        moved.append(dict(file=row['file'], source=old_key, target=key))

    # A newly generated independent card can also share a redirect from an
    # earlier generator. Keep the matching branches at the query card.
    for row in rows:
        alias = row['card'].casefold()
        target = redirects.get(alias)
        if target is None or row['canonical'].casefold() != alias:
            continue
        matching = [ref['line'] for ref in by_card[target]
                    if ref['card'].casefold() == target
                    and alias in {phrase.casefold() for phrase in ref['new']}]
        add_references(jumps[row['file']], row['card'], matching)
    return moved


def settle_redirect_collisions(jumps, links, base):
    """Replace conflicting redirects with cards, or remove redundant spellings."""
    normal = {lookup_key(key) for key in base}
    cards = defaultdict(list)
    for records in jumps.values():
        for key, body in records.items():
            cards[key.casefold()].extend(
                line for line in body.splitlines(keepends=True)
                if line.startswith('<div class="refline">')
            )
            normal.add(lookup_key(key))
    groups = defaultdict(list)
    for filename, records in links.items():
        for key, body in records.items():
            groups[lookup_key(key)].append((filename, key, body.removeprefix('@@@LINK=').rstrip('\n')))

    removed = []
    for folded, group in groups.items():
        if len(group) == 1 and folded and folded not in normal:
            continue
        redundant = False
        if folded and folded not in normal and len({target.casefold() for _, _, target in group}) == 1:
            keep = min(group, key=lambda item: (sum(c in '()' for c in item[1]), item[1].casefold()))
            group = [item for item in group if item != keep]
            redundant = True
        for filename, key, target in group:
            del links[filename][key]
            removed.append(dict(file=filename, alias=key, target=target))
            if redundant or not folded or folded == lookup_key(target) or key.casefold() in cards:
                continue
            lines = cards.get(target.casefold())
            if lines:
                add_references(jumps.setdefault(COLLISION_CARDS, {}), key, lines)
            elif target.casefold() in base:
                # Variant redirects point at base entries. A card can coexist
                # with a different normal entry under StripKey.
                add_references(jumps.setdefault('spelling_variants.txt', {}), key, [
                    f'<div class="refline"><span class="crossref"><span class="neutral">➔ </span>'
                    f'<a href="entry://{target}"><span class="refhwd">'
                    f'{escape(target)}</span></a></span></div>\n'
                ])
            else:
                raise ValueError(f'No normal target for {key!r}: {target!r}')
    return removed


def merge_shared_redirects(jumps, links, rows, reviewed):
    """Give a reviewed alias all its matching references without changing its source cards."""
    queries = {}
    for filename, records in links.items():
        if filename == 'spelling_variant_links.txt':
            continue
        for alias, body in records.items():
            folded = lookup_key(alias)
            if folded in reviewed:
                queries[folded] = (alias, body.removeprefix('@@@LINK=').rstrip('\n').casefold())

    matches = defaultdict(list)
    for row in rows:
        for folded in {lookup_key(alias) for alias in row['new'] | {row['canonical']}} & queries.keys():
            matches[folded].append(row)
    card_lines = defaultdict(set)
    for records in jumps.values():
        for key, body in records.items():
            card_lines[key.casefold()].update(body.splitlines(keepends=True))

    merged = []
    for folded, (alias, target) in queries.items():
        refs = matches[folded]
        target_lines = card_lines[target]
        if not any(row['line'] in target_lines for row in refs):
            continue
        if all(row['line'] in target_lines for row in refs):
            continue
        add_references(jumps.setdefault(COLLISION_CARDS, {}), alias, [row['line'] for row in refs])
        merged.append(dict(file=COLLISION_CARDS, alias=alias, target=target))
    return merged


def plan(project):
    jumps = {p.name: read_records(p) for p in sorted((project / 'entries-jumps').glob('*.txt'))}
    links = {p.name: read_records(p) for p in sorted((project / 'entries-links').glob('*.txt'))}
    manifest = json.loads((project / 'manifest.json').read_text(encoding='utf-8'))
    base = {r['key'].casefold() for chunk in manifest['chunks'] for r in chunk['records']}
    original_jumps = {name: records.copy() for name, records in jumps.items()}
    coverage = PhrasalCoverage(project, manifest)
    rows = references(jumps)
    moved = separate_shared_aliases(jumps, links, rows)
    support = defaultdict(set)
    old_support = defaultdict(set)
    affected = set()
    for row in rows:
        target = row['card'].casefold()
        support[target].update(a.casefold() for a in row['new'])
        old_support[target].update(a.casefold() for a in row['old'])
        if '/' in row['raw'] and row['old'] != row['new']:
            affected.add(target)

    removed = []
    for filename, records in links.items():
        if filename == 'spelling_variant_links.txt':
            continue
        for alias, body in list(records.items()):
            target = body.removeprefix('@@@LINK=').rstrip('\n')
            cf = target.casefold()
            if cf in affected and alias.casefold() in old_support[cf] - support[cf]:
                removed.append(dict(file=filename, alias=alias, target=target))
                del records[alias]

    removed_targets = {(x['alias'].casefold(), x['target'].casefold()) for x in removed}
    for row in rows:
        if (row['canonical'].casefold(), row['card'].casefold()) not in removed_targets:
            continue
        records = jumps[row['file']]
        old_key = row['card']
        canonical = row['canonical']
        body = records[old_key]
        assert body.count(row['line']) == 1
        records[old_key] = body.replace(row['line'], '', 1)
        if '<div class="refline">' not in records[old_key]:
            del records[old_key]
        add_references(records, canonical, [row['line']])
        row['card'] = canonical
        moved.append(dict(file=row['file'], source=old_key, target=canonical))

    reserved = base | {key.casefold() for records in jumps.values() for key in records}
    stripped_links = {lookup_key(key) for records in links.values() for key in records}
    collision_keys = {lookup_key(key): key for key in jumps.get(COLLISION_CARDS, {})}
    reviewed = set()
    added, skipped, merged = [], [], []
    for row in rows:
        if '/' not in row['raw'] or row['old'] == row['new']:
            continue
        for alias in sorted(row['new'], key=str.casefold):
            if alias.casefold() == row['card'].casefold():
                continue
            folded = lookup_key(alias)
            reviewed.add(folded)
            if alias.casefold() in reserved:
                destinations = [(name, key) for name, records in jumps.items()
                                for key in records if key.casefold() == alias.casefold()]
                if destinations and not any(row['line'] in jumps[name][key]
                                            for name, key in destinations):
                    same_file_keys = [key for key in jumps[row['file']]
                                      if key.casefold() == alias.casefold()]
                    key = same_file_keys[0] if same_file_keys else alias
                    filename = row['file'] if same_file_keys else COLLISION_CARDS
                    add_references(jumps.setdefault(filename, {}), key, [row['line']])
                    merged.append(dict(file=filename, alias=key, target=row['card']))
                skipped.append(dict(alias=alias, target=row['card']))
                continue
            if folded in stripped_links:
                skipped.append(dict(alias=alias, target=row['card']))
                continue
            if folded in collision_keys and row['line'] in jumps[COLLISION_CARDS][collision_keys[folded]]:
                continue
            filename = LINK_FILES[row['file']]
            links[filename][alias] = '@@@LINK=' + row['card'] + '\n'
            stripped_links.add(folded)
            added.append(dict(file=filename, alias=alias, target=row['card']))

    merged.extend(merge_shared_redirects(jumps, links, rows, reviewed))
    drop_newly_covered_rows(jumps, original_jumps, coverage)
    removed.extend(settle_redirect_collisions(jumps, links, base))

    inventory = []
    for row in rows:
        if '/' in row['raw']:
            inventory.append({k: sorted(v) if isinstance(v, set) else v
                              for k, v in row.items() if k != 'line'})
    outputs = {project / folder / name: encode_records(records)
               for folder, files in [('entries-jumps', jumps), ('entries-links', links)]
               for name, records in files.items()}
    outputs = {p: data.replace(b'\n', b'\r\n') if p.is_file() and b'\r\n' in p.read_bytes() else data
               for p, data in outputs.items()}
    outputs = {p: data for p, data in outputs.items() if not p.is_file() or p.read_bytes() != data}
    report = dict(slash_references=len(inventory), changed_files=[str(p) for p in outputs],
                  removed=removed, added=added, moved=moved, merged=merged, skipped=skipped, inventory=inventory)
    return outputs, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path('dictionary'))
    parser.add_argument('--report', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    outputs, report = plan(args.project)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for path, data in outputs.items():
        if args.apply:
            path.write_bytes(data)
        else:
            target = args.report.parent / 'proposed' / path.parent.name / path.name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    print(json.dumps({k: len(report[k]) for k in ('changed_files', 'removed', 'added', 'moved')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
