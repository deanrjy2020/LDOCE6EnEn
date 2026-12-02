"""Verify that reviewed cross-references land on the intended content."""
import re
import unittest

from tests.test_dictionary_content import bodies


ANCHOR_PREFIX = '6504937708254a64972bf4d4ccdfcc9d_'


class BareHeadwordCrossrefTests(unittest.TestCase):
    def assert_reference(self, source, link_class, target, anchor, destination, numbers=None):
        href = f'entry://{target}#{ANCHOR_PREFIX}{anchor}'
        pattern = rf'<span class="{link_class}">(?:(?!<a\b).)*<a href="{href}"'
        if numbers is not None:
            homograph, sense = numbers
            label = (f'> <span class="refhwd">{target}</span>'
                     f'<span class="refhomnum">{homograph}</span>'
                     f'<span class="refsensenum">({sense})</span></a>')
            pattern += re.escape(label)
        sources = [''.join(body.split('\n')) for body in bodies(source)]
        self.assertEqual(sum(len(re.findall(pattern, body)) for body in sources), 1,
                         f'{source} must link to {href} as a {link_class} with numbers {numbers}')

        start = f'<a name="{ANCHOR_PREFIX}{anchor}"></a>'
        sections = [
            section.split('<a name=', 1)[0]
            for body in bodies(target)
            for section in body.split(start)[1:]
        ]
        self.assertEqual(len(sections), 1, f'{href} must resolve exactly once')
        self.assertIn(destination, sections[0])

    def test_thesaurus_references_land_on_matching_boxes(self):
        for source in ('additional', 'extra'):
            with self.subTest(source=source):
                self.assert_reference(
                    source, 'thesref', 'more', 'more_2_s17',
                    '<span class="def"> in addition to an amount or number</span>',
                )

        for source in ('celebrity', 'great', 'legend', 'name', 'personality', 'superstar'):
            with self.subTest(source=source):
                self.assert_reference(
                    source, 'thesref', 'star', 'star_1_s18',
                    '<span class="secheading">a famous person</span>',
                )

    def test_gift_links_to_the_noun_sense(self):
        self.assert_reference(
            'gift', 'crossref', 'present', 'present_3_s1',
            'something you give someone on a special occasion',
            numbers=(3, 1),
        )
        self.assertFalse(any('see <span class="thesaurus">thesaurus</span> at '
                             '<a href="entry://present' in body for body in bodies('gift')))

    def test_third_reading_links_to_the_law_sense(self):
        self.assert_reference(
            'Third Reading', 'crossref', 'bill', 'bill_1_s3',
            '<span class="signpost">law</span>', numbers=(1, 3),
        )
