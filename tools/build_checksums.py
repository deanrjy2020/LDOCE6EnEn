"""Verify output hashes against an explicitly accepted md5sum snapshot."""
from pathlib import Path
import re
import tempfile

from fsutil import move_with_retry


def verify_md5(actual, snapshot, update=False):
    snapshot = Path(snapshot)
    if not actual:
        raise ValueError('No build files to verify')
    if update:
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', newline='\n',
                                             dir=snapshot.parent, delete=False) as stream:
                temporary = Path(stream.name)
                for name, digest in sorted(actual.items()):
                    if '\n' in name or '\r' in name:
                        raise ValueError('Newlines in checksum filenames are unsupported')
                    stream.write(f'{digest} *{name}\n')
            move_with_retry(temporary, snapshot, replace=True)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
        print('Updated md5.txt from the verified build.', flush=True)
        return
    if not snapshot.is_file():
        raise ValueError('md5.txt missing. Accept a reviewed build with --build --update-md5.')
    expected = {}
    for line in snapshot.read_text(encoding='utf-8').splitlines():
        match = re.fullmatch(r'([0-9a-f]{32}) \*(.+)', line)
        if not match or match[2] in expected:
            raise ValueError('Invalid or duplicate entry in md5.txt')
        expected[match[2]] = match[1]
    missing = sorted(expected.keys() - actual.keys())
    extra = sorted(actual.keys() - expected.keys())
    changed = sorted(name for name in expected.keys() & actual.keys() if expected[name] != actual[name])
    if not expected or missing or extra or changed:
        raise ValueError(f'MD5 mismatch: changed={changed}, missing={missing}, extra={extra}. '
                         'md5.txt was not modified. Review before using --build --update-md5.')
    print('MD5 verification passed against md5.txt.', flush=True)
