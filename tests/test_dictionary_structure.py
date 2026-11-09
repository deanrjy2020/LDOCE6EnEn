from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import unittest

from dictionary_structure import html_diagnostics, new_html_diagnostics


class HtmlDiagnosticsTests(unittest.TestCase):
    def test_valid_nested_markup(self):
        body = b'<div><span class="sense"><span class="def">a <i>word</i></span></span></div>'
        self.assertEqual(html_diagnostics(body), {})

    def test_crossed_tags_are_detected_even_when_counts_match(self):
        diagnostics = html_diagnostics(b'<span><div>text</span></div>')
        self.assertTrue(any(item.startswith('crossed-close:span;') for item in diagnostics))

    def test_missing_span_close(self):
        diagnostics = html_diagnostics(b'<span class="def">text')
        self.assertTrue(any(item.startswith('unclosed:span;') for item in diagnostics))

    def test_void_elements_need_no_close(self):
        body = b'<div><link href="a.css"><img src="a.png"><br><hr><input></div>'
        self.assertEqual(html_diagnostics(body), {})

    def test_optional_li_end_tags(self):
        self.assertEqual(html_diagnostics(b'<ul><li>one<li>two</ul>'), {})

    def test_optional_table_end_tags(self):
        body = b'<table><tbody><tr><td>one<td>two<tr><td>three<td>four</table>'
        self.assertEqual(html_diagnostics(body), {})

    def test_explicit_optional_end_tags(self):
        self.assertEqual(html_diagnostics(b'<ul><li>one</li><li>two</li></ul>'), {})

    def test_script_and_style_literals_are_not_markup(self):
        body = b'<script>const x = "<span>"; if (1 < 2) { x; }</script><style>a::before { content: "<div>"; }</style>'
        self.assertEqual(html_diagnostics(body), {})

    def test_comments_are_not_markup(self):
        self.assertEqual(html_diagnostics(b'<!-- <span><div> --><span>ok</span>'), {})

    def test_existing_error_is_allowed_after_text_change(self):
        before = b'<span class="def">old text'
        after = b'<span class="def">new text'
        self.assertEqual(new_html_diagnostics(before, after), [])

    def test_equal_error_counts_do_not_hide_new_error(self):
        before = b'<span class="def">text'
        after = b'<span class="example">text'
        self.assertEqual(sum(html_diagnostics(before).values()), 1)
        self.assertEqual(sum(html_diagnostics(after).values()), 1)
        self.assertEqual(len(new_html_diagnostics(before, after)), 1)

    def test_nearby_anchor_distinguishes_same_class_error(self):
        before = b'<a name="sense1"></a><span class="def">text'
        after = b'<a name="sense2"></a><span class="def">text'
        self.assertEqual(len(new_html_diagnostics(before, after)), 1)

    def test_fixed_errors_are_not_returned(self):
        self.assertEqual(new_html_diagnostics(b'<span>text', b'<span>text</span>'), [])

    def test_repeated_diagnostics_preserve_multiplicity(self):
        before = b'</span>'
        after = b'</span></span></span>'
        self.assertEqual(len(new_html_diagnostics(before, after)), 2)

    def test_forward_local_anchor_reference(self):
        body = b'<a href="entry://#sense1">go</a><a name="sense1"></a>'
        self.assertEqual(html_diagnostics(body), {})

    def test_percent_encoded_local_anchor_reference(self):
        body = b'<a href="entry://#sense%201">go</a><span id="sense 1">text</span>'
        self.assertEqual(html_diagnostics(body), {})

    def test_missing_local_anchor(self):
        diagnostics = html_diagnostics(b'<a href="entry://#missing">go</a>')
        self.assertTrue(any(item.startswith('missing-local-anchor:') for item in diagnostics))

    def test_cross_record_and_external_links_are_not_resolved(self):
        body = b'<a href="entry://word#sense">go</a><a href="sound://voice.mp3">play</a>'
        self.assertEqual(html_diagnostics(body), {})

    def test_same_id_and_name_on_one_element_is_not_duplicate(self):
        self.assertEqual(html_diagnostics(b'<a id="a" name="a"></a>'), {})

    def test_duplicate_anchor(self):
        diagnostics = html_diagnostics(b'<a name="a"></a><span id="a"></span>')
        self.assertEqual(diagnostics["duplicate-anchor:'a'"], 1)

    def test_unfinished_final_tag(self):
        diagnostics = html_diagnostics(b'<span class="def"')
        self.assertTrue(any(item.startswith('incomplete-tag;') for item in diagnostics))

    def test_self_closing_foreign_content(self):
        self.assertEqual(html_diagnostics(b'<svg><path d="M 0 0" /></svg>'), {})

    def test_self_closing_html_span_is_not_treated_as_closed(self):
        diagnostics = html_diagnostics(b'<span/>text')
        self.assertTrue(any(item.startswith('nonvoid-self-close:span;') for item in diagnostics))
        self.assertTrue(any(item.startswith('unclosed:span;') for item in diagnostics))

    def test_self_closing_html_span_is_a_regression(self):
        self.assertNotEqual(
            new_html_diagnostics(b'<span>text</span>', b'<span/>text'),
            [],
        )

    def test_self_closing_math_content(self):
        self.assertEqual(html_diagnostics(b'<math><mspace width="1em" /></math>'), {})

    def test_self_closing_foreign_roots(self):
        self.assertEqual(html_diagnostics(b'<svg/><math/>'), {})

    def test_foreign_context_ends_after_closing_root(self):
        diagnostics = html_diagnostics(b'<svg><path/></svg><span/>text')
        self.assertTrue(any(item.startswith('nonvoid-self-close:span;') for item in diagnostics))

    def test_svg_foreignobject_contains_html(self):
        diagnostics = html_diagnostics(b'<svg><foreignObject><span/></foreignObject></svg>')
        self.assertTrue(any(item.startswith('nonvoid-self-close:span;') for item in diagnostics))

    def test_invalid_utf8_is_rejected(self):
        with self.assertRaises(UnicodeDecodeError):
            html_diagnostics(b'<span>\xff</span>')

    def test_input_is_unchanged(self):
        body = b'<span class="def"> a  word &amp; </span>'
        original = bytes(body)
        html_diagnostics(body)
        self.assertEqual(body, original)


if __name__ == '__main__':
    unittest.main()
