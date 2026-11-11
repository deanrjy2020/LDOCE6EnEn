"""Content regressions for the editable dictionary source, one class per fixed bug."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from dictionary_tools import lookup_records

PROJECT = ROOT / 'dictionary'


def bodies(key):
    """Return the body (LF-joined source lines) of every record with this key."""
    found = []
    for name in sorted({record['file'] for record in lookup_records(PROJECT, key)}):
        lines = (PROJECT / name).read_text(encoding='utf-8').split('\n')
        index = 0
        while index < len(lines):
            current = lines[index]
            index += 1
            body = []
            while index < len(lines) and lines[index] != '</>':
                body.append(lines[index])
                index += 1
            index += 1
            if current.lstrip('﻿').casefold() == key.casefold():
                found.append('\n'.join(body))
    return found


class LlaGetOffHeadingTests(unittest.TestCase):
    """The LLA 'get off' exponent under 'to get off a bus, plane etc' had the truncated definition "to"."""
    HEADING = '<span class="secheading">to get off a bus, plane etc</span>\n'
    EXPONENT = ('<span class="exponent"><span onclick="d8018d6852bc49e3b3e655364cf1439c.toggle(this)" '
                'class="expandable"><span class="arrow">►</span> <span class="exp display">get off</span></span>\n'
                '<div class="content">\n')
    DEFINITION = '<span class="def"> to leave a bus, train, etc at the end of a journey</span><span class="neutral">: </span>\n'
    FIRST_EXAMPLE = ('<span class="example"><span class="neutral">· </span>'
                     'Tell the driver you want to get off at Greene Street.</span>\n')
    KEYS = ('disembark', 'disembarkation', 'dismount', 'get', 'leave')

    def test_get_off_definition_is_complete_in_each_record(self):
        for key in self.KEYS:
            with self.subTest(key=key):
                blocks = [body for body in bodies(key) if self.HEADING in body]
                self.assertEqual(len(blocks), 1)
                expected = self.HEADING + self.EXPONENT + self.DEFINITION + self.FIRST_EXAMPLE
                self.assertTrue(expected in blocks[0], f'{key}: complete get off definition not found')

    def test_no_truncated_definition_remains_under_the_heading(self):
        truncated = self.HEADING + self.EXPONENT + '<span class="def"> to </span>'
        for key in self.KEYS:
            with self.subTest(key=key):
                for body in bodies(key):
                    self.assertFalse(truncated in body, f'{key}: truncated get off definition remains')


if __name__ == '__main__':
    unittest.main()
