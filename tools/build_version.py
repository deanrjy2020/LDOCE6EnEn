"""Read the version date shared by output naming and MDX metadata."""
from datetime import date
from pathlib import Path
import re

VERSION_FILE = Path(__file__).resolve().parents[1] / 'version.txt'


def read_version(path=None):
    path = VERSION_FILE if path is None else Path(path)
    try:
        text = path.read_text(encoding='utf-8').strip()
        if not re.fullmatch(r'\d{4}\.\d{2}\.\d{2}', text):
            raise ValueError('expected YYYY.MM.DD')
        return date.fromisoformat(text.replace('.', '-'))
    except (OSError, ValueError) as error:
        raise ValueError(f'Invalid version.txt: {error}') from error
