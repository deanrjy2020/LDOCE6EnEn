"""Tests for Longman Language Activator (LLA) extraction tool and statistics."""

from collections import Counter
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

WORKSPACE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WORKSPACE / "tools"))

from extract_lla import format_statistics, run_extract, _parse_lla_block


class ExtractLLATests(unittest.TestCase):
    def test_format_statistics_empty(self):
        output = format_statistics(
            entries_with_lla=0,
            total_raw_sections=0,
            seen_records={},
            occurrence_counts=Counter(),
        )
        self.assertIn("Longman Language Activator (LLA) Statistics:", output)
        self.assertIn("Dictionary entries with LLA : 0", output)
        self.assertIn("Total section occurrences   : 0", output)
        self.assertIn("Unique sections (topics)    : 0", output)
        self.assertIn("Avg appearances per section : 0 / 0 = 0.00 times (range: 0 - 0)", output)
        self.assertIn("Total phrases               : 0", output)
        self.assertIn("Avg phrases per section     : 0 / 0 = 0.00 (range: 0 - 0)", output)
        self.assertIn("Total examples              : 0", output)
        self.assertNotIn("Book-Order Reference Coverage", output)

    def test_format_statistics_populated(self):
        records = {
            "sec1": {
                "topic": "topic1",
                "phrases": [
                    {
                        "phrase": "phrase1",
                        "items": [
                            ("def", "definition 1"),
                            ("example", "example 1"),
                            ("form", "form 1"),
                            ("variant", "var 1"),
                            ("gloss", "gloss 1"),
                        ],
                    },
                    {
                        "phrase": "phrase2",
                        "items": [
                            ("example", "example 2"),
                            ("example", "example 3"),
                        ],
                    },
                ],
            },
            "sec2": {
                "topic": "topic2",
                "phrases": [
                    {
                        "phrase": "phrase3",
                        "items": [
                            ("def", "definition 2"),
                            ("example", "example 4"),
                        ],
                    },
                ],
            },
        }
        counts = Counter({"sec1": 3, "sec2": 1})

        output = format_statistics(
            entries_with_lla=4,
            total_raw_sections=4,
            seen_records=records,
            occurrence_counts=counts,
        )

        self.assertIn("Dictionary entries with LLA : 4", output)
        self.assertIn("Total section occurrences   : 4", output)
        self.assertIn("Unique sections (topics)    : 2", output)
        self.assertIn("Avg appearances per section : 4 / 2 = 2.00 times (range: 1 - 3)", output)
        self.assertIn("Total phrases               : 3", output)
        self.assertIn("Avg phrases per section     : 3 / 2 = 1.50 (range: 1 - 2)", output)
        self.assertIn("Total examples              : 4", output)
        self.assertIn("Avg examples per section    : 4 / 2 = 2.00 (range: 1 - 3)", output)
        self.assertIn("Avg examples per phrase     : 4 / 3 = 1.33", output)
        self.assertIn("Total definitions           : 2 (avg 2 / 3 = 0.67 / phrase)", output)
        self.assertIn("Total grammatical patterns  : 1", output)
        self.assertIn("Total variants              : 1", output)
        self.assertIn("Total glosses               : 1", output)
        self.assertNotIn("Book-Order Reference Coverage", output)

    def test_run_extract_synthetic_flow(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_path = Path(tmp_dir)
            source_file = tmp_path / "source.txt"
            output_file = tmp_path / "output.txt"
            order_file = tmp_path / "order.txt"

            sample_content = (
                'headword1\n'
                '<div><span class="popheader popthes">Longman Language Activator</span>'
                '<span class="section"><span class="secheading">test topic</span>'
                '<span class="exponent"><span class="exp">word one</span>'
                '<span class="def">meaning one</span>'
                '<span class="thespropform">: form one</span>'
                '<span class="example">· Example sentence one.</span>'
                '</span></span></div>\n'
                '</>\n'
                'headword2\n'
                '<div><span class="popheader popthes">Longman Language Activator</span>'
                '<span class="section"><span class="secheading">test topic</span>'
                '<span class="exponent"><span class="exp">word one</span>'
                '<span class="def">meaning one</span>'
                '<span class="thespropform">: form one</span>'
                '<span class="example">· Example sentence one.</span>'
                '</span></span></div>\n'
                '</>\n'
            )
            source_file.write_text(sample_content, encoding="utf-8")
            order_file.write_text("test topic@@PHRASE0@@word one\n", encoding="utf-8")

            stdout_buf = io.StringIO()
            with patch("sys.stdout", stdout_buf):
                ret = run_extract(source_file, output_file, order_file)

            self.assertEqual(ret, 0)
            self.assertTrue(output_file.is_file())
            content = output_file.read_text(encoding="utf-8")
            self.assertIn("test topic@@PHRASE0@@word one", content)

            stdout_val = stdout_buf.getvalue()
            self.assertIn("Longman Language Activator (LLA) Statistics:", stdout_val)
            self.assertIn("Dictionary entries with LLA : 2", stdout_val)
            self.assertIn("Total section occurrences   : 2", stdout_val)
            self.assertIn("Unique sections (topics)    : 1", stdout_val)
            self.assertIn("Avg appearances per section : 2 / 1 = 2.00 times (range: 2 - 2)", stdout_val)
            self.assertIn("Total phrases               : 1", stdout_val)
            self.assertNotIn("Book-Order Reference Coverage", stdout_val)
            self.assertIn("Done: 1 unique topics extracted and ordered in", stdout_val)

    def test_nested_gloss_closing_paren_spacing(self):
        sample = (
            '<span class="popheader popthes">Longman Language Activator</span>'
            '<span class="section"><span class="secheading">test heading</span>'
            '<span class="exponent"><span class="exp">test phrase</span>'
            '<span class="example"><span class="neutral">· </span>test sentence'
            '<span class="gloss"><span class="neutral"> (=</span>clarification note'
            '<span class="neutral">)</span></span>.</span>'
            '</span></span>'
        )
        sections = _parse_lla_block(sample)
        self.assertEqual(len(sections), 1)
        examples = [val for kind, val in sections[0]['phrases'][0]['items'] if kind == 'example']
        self.assertEqual(len(examples), 1)
        self.assertEqual(examples[0], 'test sentence (=clarification note).')
        self.assertNotIn('(=clarification note )', examples[0])


if __name__ == "__main__":
    unittest.main()
