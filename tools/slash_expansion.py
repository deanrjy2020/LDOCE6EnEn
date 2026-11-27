"""Reviewed grouping for dictionary slash alternatives, without editing display text."""
from functools import lru_cache
from pathlib import Path
import re


@lru_cache(maxsize=1)
def rules():
    result = {}
    for line in Path(__file__).with_name('slash_expansions.tsv').read_text(encoding='utf-8').splitlines():
        if not line or line.startswith('#'):
            continue
        source, template = line.split('\t')
        if source in result:
            raise ValueError(f'Duplicate slash rule: {source}')
        result[source] = template
    return result


def expand_template(template):
    """Expand nested {alternatives|...}, then optional parenthesized words."""
    if template == '!':
        return set()
    match = re.search(r'\{([^{}]+)\}', template)
    if match:
        results = set()
        for choice in match.group(1).split('|'):
            results.update(expand_template(template[:match.start()] + choice + template[match.end():]))
        return results
    match = re.search(r'\(([^()]*)\)', template)
    if match:
        results = set()
        for choice in (match.group(1), ''):
            results.update(expand_template(template[:match.start()] + choice + template[match.end():]))
        return results
    if any(c in template for c in '{}|()/'):
        raise ValueError(f'Unexpanded slash template: {template}')
    return {' '.join(template.split())}


def reviewed_aliases(source):
    template = rules().get(source)
    return None if template is None else expand_template(template)
