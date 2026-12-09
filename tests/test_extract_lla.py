"""Tests for Longman Language Activator (LLA) extraction tool and statistics."""

from collections import Counter
from contextlib import redirect_stderr, redirect_stdout
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

WORKSPACE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WORKSPACE / "tools"))

from extract_lla import format_statistics, format_tag_line, main, run_extract, _parse_lla_block, SequentialLLAParser


class ExtractLLATests(unittest.TestCase):
    def test_cli_compares_written_output_to_repository_baseline(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            (root / "version.txt").write_text("2026.12.03\n", encoding="utf-8")
            source = root / "source.txt"
            source.write_text("headword\n<div></div>\n</>\n", encoding="utf-8")
            output = root / "custom-output.txt"
            baseline = root / "dictionary/lla/extracted_lla.txt"
            baseline.parent.mkdir(parents=True)

            for initial, expected_stdout, expected_stderr in (
                (b"", "MATCH", ""),
                (b"different\n", "", "WARNING: MISMATCH\n"),
                (None, "", "WARNING: Unable to read LLA baseline\n"),
            ):
                with self.subTest(baseline=initial):
                    if initial is None:
                        baseline.unlink()
                    else:
                        baseline.write_bytes(initial)
                    output.write_bytes(b"previous output\n")
                    stdout, stderr = io.StringIO(), io.StringIO()
                    with patch("extract_lla.ROOT", root), redirect_stdout(stdout), redirect_stderr(stderr):
                        result = main(["--source", str(source), "--output", str(output)])

                    self.assertEqual(result, 0)
                    self.assertEqual(output.read_bytes(), b"")
                    status = stdout.getvalue().splitlines()[-1]
                    if expected_stdout:
                        self.assertEqual(status, expected_stdout)
                    else:
                        self.assertTrue(status.startswith("Done:"), status)
                    self.assertEqual(stderr.getvalue(), expected_stderr)
                    self.assertEqual(baseline.read_bytes() if baseline.exists() else None, initial)

            baseline.write_bytes(b"preserve baseline\n")
            with patch("extract_lla.ROOT", root), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                result = main(["--source", str(source), "--output", str(baseline)])
            self.assertEqual(result, 1)
            self.assertEqual(baseline.read_bytes(), b"preserve baseline\n")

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
            output_bytes = output_file.read_bytes()
            self.assertNotIn(b"\r\n", output_bytes)
            self.assertTrue(output_bytes.endswith(b"\n"))
            content = output_bytes.decode("utf-8")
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

    def test_split_british_american_thespropform_merges_into_variant(self):
        # Two thespropform spans split only by a British/American registerlab
        # (section 902, 'lawyer') are one pattern with an Also variant, not
        # two patterns. The audio used to read them as Pattern one/two even
        # though defence/defense sound identical.
        sample = (
            '<span class="popheader popthes">Longman Language Activator</span>'
            '<span class="section"><span class="secheading">the people in the legal process</span>'
            '<span class="exponent"><span class="exp">lawyer</span>'
            '<span class="def"> someone who is trained in the law and who represents people in court</span>'
            '<span class="example"><span class="neutral">· </span>He refused to answer any questions until his lawyer came.</span>'
            '<span class="thespropform">defence lawyer</span><span class="neutral"> </span><span class="registerlab">British</span>'
            '<span class="thespropform"><span class="neutral">: </span>defense lawyer</span><span class="neutral"> </span><span class="registerlab">American</span>'
            '<span class="gloss"><span class="neutral"> (=</span>a lawyer who tries to prove that a person is not guilty of a crime<span class="neutral">)</span></span>'
            '<span class="example"><span class="neutral">· </span>Defense lawyer Charles Grieshammer said he was not surprised by the verdict.</span>'
            '</span></span>'
        )
        sections = _parse_lla_block(sample)
        self.assertEqual(len(sections), 1)
        forms = [val for kind, val in sections[0]['phrases'][0]['items'] if kind == 'form']
        self.assertEqual(forms, ['defence lawyer@@VARIANT@@defense lawyer'])
        line = format_tag_line(sections[0])
        self.assertIn('THESPROPFORM0@@defence lawyer@@VARIANT@@defense lawyer', line)
        self.assertNotIn('THESPROPFORM1', line)
        self.assertIn('GLOSS@@a lawyer who tries to prove that a person is not guilty of a crime', line)
        self.assertIn('EXAMPLE0@@Defense lawyer Charles Grieshammer said he was not surprised by the verdict.', line)

    def test_only_labelled_regional_thespropforms_merge_in_both_parsers(self):
        heading = (
            '<span class="popheader popthes">Longman Language Activator</span>'
            '<span class="section"><span class="secheading">food</span>'
            '<span class="exponent"><span class="exp">food</span>'
        )
        form_a = '<span class="thespropform">cook dinner</span>'
        form_b = '<span class="thespropform"><span class="neutral">: </span>order takeout</span>'
        uk = '<span class="registerlab">British</span>'
        us = '<span class="registerlab">American</span>'
        for markup, expected in (
            (form_a + form_b, ['cook dinner', 'order takeout']),
            (form_a + uk + form_b, ['cook dinner', 'order takeout']),
            (form_a + uk + form_b + uk, ['cook dinner', 'order takeout']),
            (form_a + uk + form_b.replace(': ', '') + us, ['cook dinner', 'order takeout']),
            (form_a + uk + form_b + us, ['cook dinner@@VARIANT@@order takeout']),
        ):
            raw = heading + markup + '</span></span>'
            parser = SequentialLLAParser()
            parser.feed(raw)
            parser.finish()
            for parsed in (_parse_lla_block(raw), parser.sections):
                with self.subTest(markup=markup):
                    actual = [value for kind, value in parsed[0]['phrases'][0]['items']
                              if kind == 'form']
                    self.assertEqual(actual, expected)

    def test_merged_thespropform_renumbers_following_forms(self):
        # Section 3629 shape: a form before the split pair and a form after
        # it. Merging the pair must shift the following form down by one.
        sample = (
            '<span class="popheader popthes">Longman Language Activator</span>'
            '<span class="section"><span class="secheading">a place where people over 18 can study</span>'
            '<span class="exponent"><span class="exp">college</span>'
            '<span class="thespropform">go to college</span>'
            '<span class="example"><span class="neutral">· </span>My brother never went to college.</span>'
            '<span class="thespropform">be at college</span><span class="neutral"> </span><span class="registerlab">British</span>'
            '<span class="thespropform"><span class="neutral">: </span>be in college</span><span class="neutral"> </span><span class="registerlab">American</span>'
            '<span class="example"><span class="neutral">· </span>Our youngest daughter is in college now.</span>'
            '<span class="thespropform">graduate from college</span>'
            '<span class="example"><span class="neutral">· </span>We had not seen each other since we graduated from college.</span>'
            '</span></span>'
        )
        sections = _parse_lla_block(sample)
        line = format_tag_line(sections[0])
        self.assertIn('THESPROPFORM0@@go to college', line)
        self.assertIn('THESPROPFORM1@@be at college@@VARIANT@@be in college', line)
        self.assertIn('THESPROPFORM2@@graduate from college', line)
        self.assertNotIn('THESPROPFORM3', line)


if __name__ == "__main__":
    unittest.main()
