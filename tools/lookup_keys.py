"""Lookup equivalence used by the configured StripKey MDX index."""
import string


_STRIPPED = str.maketrans('', '', string.punctuation + ' ')


def lookup_key(key):
    return key.casefold().translate(_STRIPPED)


def auxiliary_records(path):
    """Parse complete records while retaining HTML body line breaks."""
    text = path.read_text(encoding='utf-8')
    if not text:
        return
    records = text.removesuffix('\n').split('\n</>\n')
    if not records[-1].endswith('\n</>'):
        raise ValueError(f'Incomplete auxiliary record: {path}')
    records[-1] = records[-1].removesuffix('\n</>')
    for record in records:
        key, _, body = record.partition('\n')
        if key != key.strip() or not key or not body:
            raise ValueError(f'Invalid auxiliary record: {path}: {key!r}')
        yield key, body
