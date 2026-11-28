"""Check the repaired corpus sentences and the Bradford definition."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

from content_test_source import source_for

# The measurements in the drain example come from the original recipe.
# https://www.latimes.com/archives/la-xpm-1996-10-10-fo-52225-story.html
CASES = [
    ('best', 'When when they left the church', 'When they left the church', 1),
    ('Bradford, Barbara Taylor', 'popular <span class="nondv"><span class="refhwd">novel</span><span class="suffix">s</span></span> novels, many', 'popular <span class="nondv"><span class="refhwd">novel</span><span class="suffix">s</span></span>, many', 1),
    ('bride', 'When when they left the church', 'When they left the church', 1),
    ('drain', 'Slice eggplants from blossom end to to inch from stem end.', 'Slice eggplants from blossom end to 1/2 to 3/4 inch from stem end.', 1),
    ('glow', 'flickering green-gold gold light', 'flickering green-gold light', 1),
    ('nimbus', 'flickering green-gold gold light', 'flickering green-gold light', 1),
    ('put', 'song again again, <span class="colloinexa">putting</span>', 'song again, <span class="colloinexa">putting</span>', 1),
    ('putt', 'song again again, <span class="colloinexa">putting</span>', 'song again, <span class="colloinexa">putting</span>', 1),
    ('putting', 'song again again, <span class="colloinexa">putting</span>', 'song again, <span class="colloinexa">putting</span>', 1),
    ('reduce', 'They they <span class="colloinexa">reduce</span> the', 'They <span class="colloinexa">reduce</span> the', 1),
    ('stringency', '<span class="colloinexa">stringent</span> stringent <span class="colloinexa">standards</span>', '<span class="colloinexa">stringent</span> <span class="colloinexa">standards</span>', 1),
    ('stringent', '<span class="colloinexa">stringent</span> stringent <span class="colloinexa">standards</span>', '<span class="colloinexa">stringent</span> <span class="colloinexa">standards</span>', 1),
    ('stringently', '<span class="colloinexa">stringent</span> stringent <span class="colloinexa">standards</span>', '<span class="colloinexa">stringent</span> <span class="colloinexa">standards</span>', 1),
    ('urgent', '<span class="colloinexa">urgent questions</span> questions.', '<span class="colloinexa">urgent questions</span>.', 1),
    ('urgently', '<span class="colloinexa">urgent questions</span> questions.', '<span class="colloinexa">urgent questions</span>.', 1),
]


class ReviewedRepetitionTests(unittest.TestCase):
    def test_all_reviewed_copies_have_the_correct_text(self):
        source = source_for(ROOT / 'dictionary')
        for key, before, after, count in CASES:
            with self.subTest(key=key):
                bodies = source.bodies(key)
                self.assertFalse(any(before in body for body in bodies))
                self.assertGreaterEqual(sum(body.count(after) for body in bodies), count)
