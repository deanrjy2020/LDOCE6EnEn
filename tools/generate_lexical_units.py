#!/usr/bin/env python3
"""Generate lexical units standalone jump cards and alias redirects."""

import argparse
from collections import defaultdict
import html
import json
from pathlib import Path
import re
import sys

from slash_expansion import reviewed_aliases

ROOT = Path(__file__).resolve().parents[1]

LABEL_CLASSES = {
    'registerlab',
    'geo',
    'variant',
    'brevariant',
    'amevariant',
    'gram',
    'inflections',
}

# Variants moved out of spelling_variant_links.txt so their lexunit jump cards can show both links
VARIANT_MERGE_TARGETS = {
    'across the board': 'across-the-board',
    'for ever': 'forever',
    'out of the way': 'out-of-the-way',
}

# Keep established card keys and index the other branches as lookup aliases.
_CANONICAL_LOOKUP_KEYS = {
    'find it in your heart/yourself to do': 'find it in your heart to do',
    'know something/nothing about': 'know nothing about',
    'know something/nothing of': 'know nothing of',
}

PLACEHOLDER_WORD = r"(?:somebody's|something's|someone's|one's|sb's|sth's|somebody|something|someone|yourself|oneself|sb|sth)"
PLACEHOLDER_GROUP = rf'{PLACEHOLDER_WORD}(?:\s*/\s*{PLACEHOLDER_WORD})*'
PLACEHOLDER_RE = re.compile(
    # Negative lookbehind (?<!-) prevents matching "something" in "thirty-something".
    rf'\(\s*{PLACEHOLDER_GROUP}\s*\)|(?<!-)\b{PLACEHOLDER_GROUP}\b',
    re.IGNORECASE,
)


def extract_span_at(text, idx):
    """Extract a balanced <span ...>...</span> starting at idx."""
    gt = text.find('>', idx)
    if gt == -1:
        return None, idx
    depth = 1
    i = gt + 1
    n = len(text)
    while i < n and depth > 0:
        if text[i:i + 6] == '<span ' or text[i:i + 5] == '<span>':
            depth += 1
            i += 5
        elif text[i:i + 7] == '</span>':
            depth -= 1
            if depth == 0:
                return text[idx:i + 7], i + 7
            i += 7
        else:
            i += 1
    return None, idx


def extract_trailing_labels_and_def(body_flat, start_pos):
    """Extract contiguous label spans and the first following def span."""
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
        if cls in LABEL_CLASSES:
            span_html, pos = extract_span_at(body_flat, pos)
            if span_html is None:
                break
            # Strip stray unmatched ')' when the opening '(' appeared before <a name="...">
            if span_html.count(')') > span_html.count('(') and span_html.endswith(')</span>'):
                span_html = span_html[:-len(')</span>')] + '</span>'
            labels.append(span_html)
        else:
            break

    def_html = ''
    while pos < n and body_flat[pos] == ' ':
        pos += 1
    m_next = re.match(r'<span class="([^"]+)">', body_flat[pos:])
    if m_next:
        next_cls = m_next.group(1).split()[0]
        if next_cls == 'def':
            span_html, _ = extract_span_at(body_flat, pos)
            if span_html:
                def_html = span_html
        elif next_cls == 'subsense':
            sub_defs = []
            while pos < n:
                while pos < n and body_flat[pos] == ' ':
                    pos += 1
                m_sub = re.match(r'<span class="subsense(?:\s+[^"]*)?">', body_flat[pos:])
                if not m_sub:
                    break
                sub_html, pos = extract_span_at(body_flat, pos)
                if not sub_html:
                    break
                num_idx = sub_html.find('<span class="sensenum">')
                num_html = ''
                if num_idx != -1:
                    num_span, _ = extract_span_at(sub_html, num_idx)
                    if num_span:
                        num_html = num_span
                def_idx = sub_html.find('<span class="def">')
                if def_idx != -1:
                    span_html, _ = extract_span_at(sub_html, def_idx)
                    if span_html:
                        sub_defs.append((num_html, span_html))
            if len(sub_defs) == 1:
                def_html = sub_defs[0][1]
            elif len(sub_defs) > 1:
                parts = []
                for num_html, span_html in sub_defs:
                    if num_html:
                        parts.append(f'{num_html} {span_html}')
                    else:
                        parts.append(span_html)
                def_html = '<span class="neutral">; </span>'.join(parts)

    return ''.join(labels), def_html


def _is_placeholder_alt(alt):
    """True if a slash-group alternative is exactly one placeholder word."""
    return re.fullmatch(PLACEHOLDER_WORD, alt.strip('()'), flags=re.IGNORECASE) is not None


# Quantifier pronouns that contrast with a placeholder instead of being one:
# "something/nothing" is a genuine either/or, not a placeholder slot to drop.
_QUANTIFIER_PRONOUNS = frozenset({
    'nothing', 'anything', 'everything', 'nobody', 'anybody', 'everybody', 'none',
})

# Words that can stand as the survivor of a slash group after a placeholder
# alternative is dropped: determiners and reflexive pronouns.  A content
# word (verb, noun, preposition) as survivor usually means the slash
# separates two whole phrases ("be dying for something/to do something"),
# not alternatives inside one phrase, so those groups are left alone.
_SURVIVOR_WORDS = frozenset({
    'a', 'an', 'the', 'this', 'that', 'these', 'those',
    'my', 'your', 'his', 'her', 'its', 'our', 'their',
    'some', 'many', 'few', 'several', 'all', 'any', 'no', 'one',
    'myself', 'yourself', 'himself', 'herself', 'itself', 'ourselves',
    'themselves', 'oneself',
})
_DETERMINER_WORDS = _SURVIVOR_WORDS - frozenset({
    'myself', 'yourself', 'himself', 'herself', 'itself', 'ourselves',
    'themselves', 'oneself',
})


def _slash_aware_placeholder_removal(base):
    """Drop placeholder alternatives out of slash groups as whole alternatives.

    Within one slash group, a placeholder alternative is removed and the
    survivors are re-joined: one survivor stands plain (no slash), several
    stay slashed.  A group is left untouched (so the old per-word removal
    still applies to it) unless it is clearly an alternatives-inside-one-
    phrase group: every surviving alternative must be a determiner or a
    reflexive pronoun (or the group is the first token of the phrase, as in
    "Elvis/somebody/something ..."), the group must not span a parenthesis,
    and the survivor must not be a word that recurs elsewhere in the phrase
    (which marks a slash between whole phrases).  A group is kept whole
    when a survivor is a quantifier pronoun (something/nothing is a genuine
    either/or, not a placeholder slot).  A group whose every alternative is
    a placeholder is dropped as a whole token.
    """
    tokens = base.split(' ')
    slash_words_by_token = []
    for tok in tokens:
        words = set()
        if '/' in tok:
            for alt in tok.split('/'):
                words.add(alt.strip('()').lower())
        slash_words_by_token.append(words)
    standalone_words = {t.lower() for t in tokens if '/' not in t}
    out = []
    for idx, tok in enumerate(tokens):
        if '/' not in tok:
            out.append(tok)
            continue
        alts = tok.split('/')
        if not any(_is_placeholder_alt(a) for a in alts):
            out.append(tok)
            continue
        remaining = [a for a in alts if not _is_placeholder_alt(a)]
        if not remaining:
            out.append('')
            continue
        if any(a.lower() in _QUANTIFIER_PRONOUNS for a in remaining):
            out.append(tok)
            continue
        if '(' in tok or ')' in tok:
            out.append(tok)
            continue
        survivors_ok = False
        if len(remaining) == 1:
            survivor = remaining[0].lower()
            survivors_ok = (
                survivor in _SURVIVOR_WORDS or idx == 0
            )
        else:
            survivors_ok = all(a.lower() in _DETERMINER_WORDS for a in remaining)
        if not survivors_ok:
            out.append(tok)
            continue
        # The survivor must not be a word that recurs elsewhere in the phrase:
        # a recurring word marks a slash between whole phrases sharing it
        # ("the prince of something/a prince among something",
        # "there is something wrong/something is wrong").
        survivors = {a.lower() for a in remaining}
        other_slash_words = set()
        for j, words in enumerate(slash_words_by_token):
            if j != idx:
                other_slash_words |= words
        nxt = tokens[idx + 1] if idx + 1 < len(tokens) else ''
        nxt_word = nxt.strip('()').lower()
        earlier = {t.strip('()').lower() for t in tokens[:idx] if '/' not in t}
        if survivors & standalone_words or survivors & other_slash_words:
            out.append(tok)
            continue
        if nxt_word and nxt_word in earlier:
            out.append(tok)
            continue
        if len(remaining) == 1:
            out.append(remaining[0])
        else:
            out.append('/'.join(remaining))
    return ' '.join(t for t in out if t != '')


def _clean_trailing_comma(text):
    """Collapse a space before a comma and strip a trailing comma.

    Only the trailing comma goes; internal commas are kept (attached to the
    preceding word, e.g. "it's one thing to, it's another thing to").
    Trailing periods that belong to abbreviations are never touched here.
    """
    s = re.sub(r'\s+,', ',', text)
    s = s.rstrip()
    if s.endswith(','):
        s = s[:-1].rstrip()
    return s


def normalize_without_placeholders(text):
    """Unconditionally remove ↔, '...', 'etc', '!', and '?', then strip placeholders if >=2 words remain."""
    base = html.unescape(text).replace('↔', ' ')
    base = re.sub(r'\betc\.?\b', '', base, flags=re.IGNORECASE)
    base = base.replace('...', '')
    base = base.replace('!', '').replace('?', '')
    base = re.sub(r'\s*/\s*', '/', base)
    base = ' '.join(base.split()).strip(' /')

    # Preserve literal branches that resemble removable placeholders.
    if base in {
        "what's the matter/something's the matter/nothing's the matter",
        'leave a lot/something/much to be desired',
        'explain (to somebody) why/how/what',
    }:
        return base
    if base == 'no amount of something can/will do something':
        return base.removesuffix(' something')
    if base == "it's time somebody did something":
        return "it's time somebody did"
    if base == '5 percent (5%)/10 percent (10%)':
        return '5 percent/5%/10 percent/10%'
    if base == 'on an equal footing (with somebody/something)/on the same footing (as somebody/something)':
        return 'on an equal footing (with)/on the same footing (as)'

    # Keep the required person before the infinitive. Removing that slot
    # can collapse distinct constructions or put two instances of "to" together.
    if base in {
        "be in somebody's power",
        "be in/within somebody's power (to do something)",
        'appeal to somebody to do something',
        'beckon (to) somebody to do something',
        'call for somebody to do something',
        'find it in your heart/yourself to do something',
        'it occurs to somebody to do something',
        'leave it to somebody (to do something)',
        'leave it (up) to somebody to do something',
        'look to somebody to do something',
        'motion to somebody to do something',
        'owe it to somebody to do something',
        'owe it to yourself to do something',
        'sign to somebody to do something',
        'signal (to) somebody to do something',
    }:
        return base.replace('to do something', 'to do')

    # Old-style strip, used only for the <2-words fallback and the
    # possessive-apostrophe guard: their semantics are unchanged, so a phrase
    # the old strip reduced to fewer than 2 words (e.g. "the/somebody's
    # Saviour" -> "the/Saviour") still keeps its placeholder.
    s_old = PLACEHOLDER_RE.sub('', base)
    s_old = re.sub(r'\(\s*\)', '', s_old)
    s_old = re.sub(r'\s*/\s*', '/', s_old)
    s_old = re.sub(r'/+', '/', s_old)
    s_old = ' '.join(s_old.split()).strip(' /')
    if len(s_old.split()) < 2:
        return base
    # Guard: if stripping left a slash-segment starting with an apostrophe (e.g.
    # "something's the matter" -> "'s the matter"), the placeholder was part of a
    # possessive contraction and stripping broke the token — fall back to original.
    if any(seg.startswith("'") for seg in s_old.split('/')):
        return base

    # Slash-group-aware removal first, so a dropped placeholder does not
    # leave its neighbours slashed together (e.g. "a/somebody's picture"
    # must become "a picture", not "a/picture").
    s = _slash_aware_placeholder_removal(base)
    # Remove any placeholders that remain, token by token.  Only a slash
    # token whose surviving alternative is a quantifier pronoun is kept
    # whole (something/nothing is a genuine either/or); every other slash
    # token gets the old per-word removal inside it, so a group the
    # slash-aware step declined (a slash between whole phrases, a group
    # spanning a parenthesis) keeps exactly its previous output.
    parts = []
    for tok in s.split(' '):
        if '/' in tok and any(_is_placeholder_alt(a) for a in tok.split('/')):
            remaining = [a for a in tok.split('/') if not _is_placeholder_alt(a)]
            if any(a.lower() in _QUANTIFIER_PRONOUNS for a in remaining):
                parts.append(tok)
                continue
        parts.append(PLACEHOLDER_RE.sub('', tok))
    s = ' '.join(parts)
    s = re.sub(r'\(\s*\)', '', s)
    s = re.sub(r'\s*/\s*', '/', s)
    # Collapse double slashes from middle-segment removal (Bug 2).
    s = re.sub(r'/+', '/', s)
    s = ' '.join(s.split()).strip(' /')
    if len(s.split()) < 2:
        return base
    if any(seg.startswith("'") for seg in s.split('/')):
        return base
    # In these expressions, "to yourself" is required. Dropping the
    # reflexive would generate the unrelated modal lookup "have to".
    if s.casefold() in {'have (all) to', 'have (got) (all) to'} and base.casefold().endswith(' to yourself'):
        return f'{s} {base.rsplit(" ", 1)[-1]}'
    return s


def to_canonical_key(text):
    """Strip optional-word parentheses from normalized text, matching phrasal_verbs.py."""
    s = normalize_without_placeholders(text)
    s = re.sub(r'[()]', '', s)
    s = re.sub(r'\s*/\s*', '/', s)
    s = ' '.join(s.split()).strip(' /')
    key = _clean_trailing_comma(s)
    return _CANONICAL_LOOKUP_KEYS.get(key, key)


def expand_parens(text):
    """Return variants with optional (...) text included and omitted."""
    results = set()
    if '(' not in text:
        return results

    def _expand(current):
        m = re.search(r'\(([^()]+)\)', current)
        if not m:
            cleaned = ' '.join(current.split())
            if cleaned and cleaned != text:
                results.add(cleaned)
            return
        opt = m.group(1).strip()
        with_opt = current[:m.start()] + opt + current[m.end():]
        without_opt = current[:m.start()] + current[m.end():]
        _expand(with_opt)
        _expand(without_opt)

    _expand(text)
    return results


def expand_slashes(text):
    """Expand slash alternatives for both single-word and multi-word slash groups."""
    if '/' not in text:
        return set()

    results = set()
    parts = [p.strip() for p in text.split('/')]
    if any(not p for p in parts):
        return results

    first_tokens = parts[0].split()
    last_tokens = parts[-1].split()
    if not first_tokens or not last_tokens:
        return results

    # Case 1: Full-phrase slash alternatives (e.g. "Psychology 101/Economics 101")
    # Detected when all parts have spaces AND either parts share a trailing token (e.g. "101")
    # or the token after '/' is capitalized / token before '/' is numeric.
    if all(' ' in p for p in parts) and (
        first_tokens[-1].lower() == last_tokens[-1].lower()
        or first_tokens[-1].isdigit()
        or last_tokens[0][0].isupper()
    ):
        for p in parts:
            results.add(' '.join(p.split()))
        return results

    # Skip mismatched currency/numeric unit splits like "$100/50 cents a clip"
    if re.search(r'[$£€¢]\d|\d[¢%]', first_tokens[-1]) and any(
        re.search(r'\d', t) for t in last_tokens[:1]
    ) and len(last_tokens) > 1 and last_tokens[1].lower() in {'cents', 'pence', 'percent', '%'}:
        return results

    # Case 2: Standard single-token slash group inside a phrase,
    # e.g. "accept responsibility/blame for something" or "camping gear/equipment"
    prefix = ' '.join(first_tokens[:-1])
    suffix = ' '.join(last_tokens[1:])
    alts = [first_tokens[-1]] + parts[1:-1] + [last_tokens[0]]

    # Only treat middle parts as single-word alternatives if they have no spaces
    if all(' ' not in a for a in alts):
        for a in alts:
            candidate = ' '.join(x for x in (prefix, a, suffix) if x)
            if candidate and candidate != text:
                results.add(candidate)
    else:
        # Mixed multi-word parts: fall back to per-part
        for p in parts:
            if p != text:
                results.add(' '.join(p.split()))

    return results


def _has_balanced_parens(text):
    depth = 0
    for ch in text:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def _to_sb_sth_alias(text):
    """Convert remaining somebody/someone/something placeholders to sb/sth."""
    s = re.sub(r"\b(?:somebody's|someone's)\b", "sb's", text, flags=re.IGNORECASE)
    s = re.sub(r"\b(?:somebody|someone)\b", 'sb', s, flags=re.IGNORECASE)
    s = re.sub(r"\bsomething\b", 'sth', s, flags=re.IGNORECASE)
    return ' '.join(s.split())


def _legacy_generate_aliases(canonical, seed_with_parens):
    """Generate candidate lookup aliases from the parenthesized seed and canonical key."""
    candidates = set()
    single_word_slash_aliases = set()

    # 1. Expand parentheses first so slashes inside (...) don't leave broken parens
    paren_seeds = {canonical, seed_with_parens}
    for p_var in expand_parens(seed_with_parens):
        paren_seeds.add(p_var)
        candidates.add(p_var)

    # 2. Expand slashes on each balanced seed (and expand any remaining parens)
    for seed in list(paren_seeds):
        if not _has_balanced_parens(seed):
            continue
        is_single_token_slash = ('/' in seed and ' ' not in seed)
        for s_var in expand_slashes(seed):
            if _has_balanced_parens(s_var):
                if is_single_token_slash and len(s_var.split()) == 1:
                    single_word_slash_aliases.add(s_var)
                else:
                    candidates.add(s_var)
                for p_var in expand_parens(s_var):
                    candidates.add(p_var)

    # 3. Generate sb/sth shorthand aliases for any preserved placeholders
    for item in list(candidates | {canonical}):
        if _has_balanced_parens(item):
            sb_sth = _to_sb_sth_alias(item)
            if sb_sth != item:
                candidates.add(sb_sth)

    # Filter out: self, unbalanced parens, single-word aliases, and aliases containing
    # a slash (slash in a lookup key is not useful and confuses some readers).
    # Alias candidates are HTML-unescaped and trailing-comma cleaned, so a
    # canonical key that lost its trailing comma does not leave comma'd aliases.
    def _clean_alias(c):
        return _clean_trailing_comma(html.unescape(c))

    aliases = {
        _clean_alias(c) for c in candidates
        if c and _clean_alias(c) and _clean_alias(c) != canonical
        and len(_clean_alias(c).split()) >= 2
        and _has_balanced_parens(c)
        and '/' not in c
    }
    aliases.update(
        _clean_alias(c) for c in single_word_slash_aliases
        if c and _clean_alias(c) and _clean_alias(c) != canonical
        and _has_balanced_parens(c)
    )
    return sorted(aliases)


def strip_key_parentheses(key):
    """Remove optional-word delimiters while retaining their text."""
    if '(' in key or ')' in key:
        return ' '.join(key.replace('(', '').replace(')', '').split())
    return key


def generate_aliases(canonical, seed_with_parens):
    """Use reviewed phrase boundaries where token-level slash splitting is ambiguous."""
    expanded = reviewed_aliases(seed_with_parens)
    if expanded is None:
        aliases = {strip_key_parentheses(alias)
                   for alias in _legacy_generate_aliases(canonical, seed_with_parens)}
        return sorted(aliases - {canonical, ''})
    # Reviewed templates in tools/slash_expansions.tsv were explicitly reviewed,
    # so their expansions are kept regardless of word count (Class F: a
    # single-word expansion such as "10-denier" is a genuine lookup).  The
    # legacy path keeps its own single-word handling above; this change
    # applies only to reviewed-template expansions.  The canonical itself
    # and any expansion still containing a slash are still excluded.
    aliases = {
        _clean_trailing_comma(strip_key_parentheses(html.unescape(s))) for s in expanded
        if s and '/' not in s
    } - {canonical, ''}
    for phrase in list(aliases | {canonical}):
        shorthand = _to_sb_sth_alias(phrase)
        if shorthand != phrase and '/' not in shorthand:
            aliases.add(shorthand)
    return sorted(aliases)


def load_existing_keys(project_dir):
    """Load all keys from manifest.json, phrasal_verbs.txt, and existing links."""
    project_dir = Path(project_dir)
    manifest_path = project_dir / 'manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    manifest_keys = {r['key'] for c in manifest['chunks'] for r in c['records']}

    def _read_txt_keys(path):
        keys = set()
        if path.is_file():
            for rec in path.read_text(encoding='utf-8').split('</>\n'):
                if rec.strip():
                    keys.add(rec.split('\n', 1)[0].strip())
        return keys

    def _read_txt_links(path):
        mapping = {}
        if path.is_file():
            for rec in path.read_text(encoding='utf-8').split('</>\n'):
                if rec.strip():
                    k, v = rec.split('\n', 1)
                    mapping[k.strip()] = v.replace('@@@LINK=', '').strip()
        return mapping

    pv_cards = _read_txt_keys(project_dir / 'entries-jumps' / 'phrasal_verbs.txt')
    pv_links_map = _read_txt_links(project_dir / 'entries-links' / 'phrasal_verb_links.txt')
    var_links = _read_txt_keys(project_dir / 'entries-links' / 'spelling_variant_links.txt')

    return {
        'manifest': manifest_keys,
        'pv_cards': pv_cards,
        'pv_links': set(pv_links_map.keys()),
        'pv_links_map': pv_links_map,
        'var_links': var_links,
    }


def scan_phrvb_anchors(project_dir):
    """Return {(host, anchor)} for all lexunits located inside <span class="phrvbentry">."""
    entries_dir = Path(project_dir) / 'entries'
    in_phrvb = set()
    for shard in sorted(entries_dir.glob('*.txt')):
        for rec in shard.read_text(encoding='utf-8').split('</>\n'):
            if 'class="phrvbentry"' not in rec or 'lexunit' not in rec:
                continue
            lines = rec.strip().split('\n', 1)
            if len(lines) < 2:
                continue
            host = lines[0].strip()
            body_flat = lines[1].replace('\n', '')
            idx = 0
            while True:
                pos = body_flat.find('<span class="phrvbentry">', idx)
                if pos == -1:
                    break
                span_html, end_pos = extract_span_at(body_flat, pos)
                if span_html:
                    for m in re.finditer(r'<a name="([^"]+)"></a>\s*<span class="lexunit', span_html):
                        in_phrvb.add((host, m.group(1)))
                    idx = end_pos
                else:
                    idx = pos + 25
    return in_phrvb


def scan_lexical_units(project_dir, only_keys=None):
    """Scan dictionary/entries/*.txt for real lexunit spans (excluding menuitem)."""
    entries_dir = Path(project_dir) / 'entries'
    if not entries_dir.is_dir():
        raise FileNotFoundError(f'Missing entries directory: {entries_dir}')

    in_phrvb = scan_phrvb_anchors(project_dir)
    entries_by_key = defaultdict(list)
    only_set = set(only_keys) if only_keys else None

    for shard in sorted(entries_dir.glob('*.txt')):
        content = shard.read_text(encoding='utf-8')
        for rec in content.split('</>\n'):
            if 'lexunit' not in rec:
                continue
            lines = rec.strip().split('\n', 1)
            if len(lines) < 2:
                continue
            host = lines[0].strip()
            body_flat = lines[1].replace('\n', '')

            for m in re.finditer(
                r'<a name="([^"]+)"></a>\s*<span class="lexunit(?:\s+[^"]*)?">([^<]*)</span>',
                body_flat,
            ):
                anchor = m.group(1)
                raw_text = ' '.join(m.group(2).split())
                if not raw_text:
                    continue
                seed_with_parens = normalize_without_placeholders(raw_text)
                canonical = to_canonical_key(raw_text)
                if not canonical:
                    continue
                if only_set is not None and raw_text not in only_set and canonical not in only_set:
                    continue
                labels_html, def_html = extract_trailing_labels_and_def(body_flat, m.end())
                entries_by_key[canonical].append({
                    'host': host,
                    'anchor': anchor,
                    'canonical': canonical,
                    'seed_with_parens': seed_with_parens,
                    'raw_text': raw_text,
                    'labels_html': labels_html,
                    'def_html': def_html,
                    'in_phrvb': (host, anchor) in in_phrvb,
                })

    return entries_by_key


def _pick_preferred_anchor_owner(canonical, group):
    """Pick the true owner host when multiple entries embed the exact same anchor."""
    canon_words = set(re.findall(r'[a-z0-9]+', canonical.lower()))

    def _score(item):
        host = item['host']
        anchor = item['anchor'].lower()
        host_slug = re.sub(r'[^a-z0-9]+', '_', host.lower()).strip('_')
        # 0 = anchor prefix explicitly names this host (e.g. ..._doctrine_s3 -> doctrine)
        anchor_match = 0 if (host_slug and f'_{host_slug}_' in anchor) else 1
        # 0 = host appears as a word in canonical
        in_canon = 0 if host.lower() in canon_words else 1
        return (anchor_match, in_canon, len(host), host.lower())

    return min(group, key=_score)


def build_cards_and_links(entries_by_key, existing):
    """Build jump cards and @@@LINK= redirects while avoiding @@@LINK= conflicts."""
    # Cards cannot share a key with @@@LINK= files (spelling_variant_links.txt).
    # Cards sharing a key with manifest.json (exact or case-insensitive) are kept.
    # For phrasal_verbs.txt / phrasal_verb_links.txt, skip items inside phrvbentry
    # and keep/merge items outside phrvbentry.
    forbidden_card_cf = {k.casefold() for k in existing['var_links']}
    manifest_cf = {k.casefold() for k in existing['manifest']}
    forbidden_link_keys = (
        existing['manifest']
        | existing['var_links']
        | existing['pv_cards']
        | existing['pv_links']
    )
    pv_keys = {k.casefold() for k in existing['pv_cards'] | existing['pv_links']}

    card_items = defaultdict(list)
    skipped_canonical = []

    for canonical, items in sorted(entries_by_key.items()):
        canon_cf = canonical.casefold()
        if canon_cf in forbidden_card_cf:
            skipped_canonical.append(canonical)
            continue
        if canon_cf in pv_keys:
            items = [it for it in items if not it.get('in_phrvb', False)]
            if not items:
                skipped_canonical.append(canonical)
                continue
        by_anchor = defaultdict(list)
        no_anchor = []
        for item in items:
            if item['anchor']:
                by_anchor[item['anchor']].append(item)
            else:
                no_anchor.append(item)
        deduped = [_pick_preferred_anchor_owner(canonical, grp) for grp in by_anchor.values()]
        deduped.extend(no_anchor)
        for item in deduped:
            if not any(
                x['host'] == item['host'] and x['anchor'] == item['anchor']
                for x in card_items[canonical]
            ):
                card_items[canonical].append(item)

    cards = {}
    for canonical, items in sorted(card_items.items()):
        lines = ['<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css"><div class="entry"><div class="phrvbref">']
        if canonical in VARIANT_MERGE_TARGETS:
            var_target = VARIANT_MERGE_TARGETS[canonical]
            lines.append(
                f'<div class="refline"><span class="crossref"><span class="neutral">➔ </span>'
                f'<a href="entry://{var_target}"><span class="lexunit">{canonical}</span>'
                f'<span class="neutral"> at </span><span class="refhwd">{var_target}</span></a></span></div>'
            )
        for item in items:
            host = item['host']
            anchor = item['anchor']
            raw_text = item['raw_text']
            labels_html = item['labels_html']
            def_html = item['def_html']
            href = f'entry://{host}#{anchor}' if anchor else f'entry://{host}'
            def_suffix = f'<span class="neutral"> — </span>{def_html}' if def_html else ''
            lines.append(
                f'<div class="refline"><span class="crossref"><span class="neutral">➔ </span>'
                f'<a href="{href}"><span class="lexunit">{raw_text}</span>{labels_html}'
                f'<span class="neutral"> at </span><span class="refhwd">{host}</span></a></span>'
                f'{def_suffix}</div>'
            )
        lines.append('</div></div>')
        cards[canonical] = '\n'.join(lines)

    cards_cf = {k.casefold() for k in cards}
    forbidden_link_cf = {k.casefold() for k in forbidden_link_keys} | manifest_cf
    links = {}
    links_cf = set()
    skipped_aliases = []
    for canonical, items in sorted(card_items.items()):
        for item in items:
            for alias in generate_aliases(canonical, item['seed_with_parens']):
                alias_cf = alias.casefold()
                if alias_cf in cards_cf or alias_cf in forbidden_link_cf:
                    skipped_aliases.append((alias, canonical))
                    continue
                if alias_cf in links_cf:
                    # Keep first deterministic target; do not overwrite silently without notice
                    continue
                links[alias] = canonical
                links_cf.add(alias_cf)

    stats = {
        'cards': len(cards),
        'links': len(links),
        'skipped_canonical': len(skipped_canonical),
        'skipped_aliases': len(skipped_aliases),
    }
    return cards, links, stats


def write_outputs(cards, links, cards_path, links_path):
    """Write jump cards and @@@LINK= redirects to disk."""
    cards_path = Path(cards_path)
    links_path = Path(links_path)
    cards_path.parent.mkdir(parents=True, exist_ok=True)
    links_path.parent.mkdir(parents=True, exist_ok=True)

    cards_text = '\n'.join(f'{k}\n{v}\n</>' for k, v in sorted(cards.items(), key=lambda x: x[0].casefold())) + '\n'
    links_text = '\n'.join(f'{k}\n@@@LINK={v}\n</>' for k, v in sorted(links.items(), key=lambda x: x[0].casefold())) + '\n'

    cards_path.write_text(cards_text, encoding='utf-8')
    links_path.write_text(links_text, encoding='utf-8')
    print(f'Wrote {len(cards)} jump cards to {cards_path}')
    print(f'Wrote {len(links)} link redirects to {links_path}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=ROOT / 'dictionary',
                        help='Path to dictionary source directory')
    parser.add_argument('--cards-out', type=Path,
                        default=ROOT / 'dictionary/entries-jumps/lexical_units.txt',
                        help='Output path for jump cards')
    parser.add_argument('--links-out', type=Path,
                        default=ROOT / 'dictionary/entries-links/lexical_unit_links.txt',
                        help='Output path for link redirects')
    parser.add_argument('--only-keys', nargs='+',
                        help='Restrict generation to specific canonical lexunit keys')
    parser.add_argument('--dry-run', action='store_true',
                        help='Print statistics without writing files')
    args = parser.parse_args()

    existing = load_existing_keys(args.project)
    entries_by_key = scan_lexical_units(args.project, only_keys=args.only_keys)
    cards, links, stats = build_cards_and_links(entries_by_key, existing)

    print(
        f"Stats: cards={stats['cards']}, links={stats['links']}, "
        f"skipped_canonical={stats['skipped_canonical']}, skipped_aliases={stats['skipped_aliases']}"
    )
    if args.dry_run:
        return
    write_outputs(cards, links, args.cards_out, args.links_out)


if __name__ == '__main__':
    main()
