"""Small filesystem helpers."""
from pathlib import Path
import time


def move_with_retry(source, target, replace=False, attempts=20, delay=0.25):
    """Rename (or replace) a path; retry on Windows PermissionError, where scanners briefly lock new files."""
    source = Path(source)
    for attempt in range(attempts):
        try:
            return source.replace(target) if replace else source.rename(target)
        except PermissionError:
            if attempt == attempts - 1:
                raise
            time.sleep(delay)


def md5_digest(stream):
    """Compute MD5 hexdigest from an open binary stream, compatible across Python >= 3.10."""
    import hashlib
    file_digest = getattr(hashlib, 'file_digest', None)
    if callable(file_digest):
        return file_digest(stream, 'md5').hexdigest()
    hasher = hashlib.md5()
    while chunk := stream.read(65536):
        hasher.update(chunk)
    return hasher.hexdigest()
