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
