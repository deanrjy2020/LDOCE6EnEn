"""Regression tests for double commas and double periods in corpus examples."""
from pathlib import Path
import re
from string import ascii_letters, digits
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from content_test_source import source_for


class DoublePunctuationErrataTests(unittest.TestCase):
    def setUp(self):
        self.source = source_for(ROOT / 'dictionary')

    def test_double_commas_absent(self):
        """Verify no double commas remain in entry shards (except intentional photo caption placeholder)."""
        for path in (ROOT / 'dictionary/entries').glob('part-*.txt'):
            if path.name == 'part-219.txt':
                continue
            text = path.read_text(encoding='utf-8')
            self.assertNotIn(',,', text, f"Found double comma in {path.name}")

    def test_representative_comma_fixes(self):
        """Verify fixed representative comma contexts."""
        text_answer = ''.join(self.source.bodies('answer'))
        self.assertIn('Link editor.', text_answer)
        self.assertNotIn('Link editor,,', text_answer)

        text_allout = ''.join(self.source.bodies('all-out'))
        self.assertIn('gusty, rainy, and misty dawn', text_allout)
        self.assertNotIn('gusty,, rainy', text_allout)

        text_checkout = ''.join(self.source.bodies('checkout'))
        self.assertIn('assistants, enjoy a break', text_checkout)
        self.assertNotIn('assistants,, enjoy', text_checkout)

    def test_double_dots_at_tag_endings_absent(self):
        """Verify no word-ending double periods remain before closing tags (excluding preserved trailing clause)."""
        pattern = re.compile(r'\.\.(?=</li>|</span>)')
        word_endings = ascii_letters + digits
        for path in (ROOT / 'dictionary/entries').glob('part-*.txt'):
            text = path.read_text(encoding='utf-8')
            # Exclude known preserved trailing clause in confreres
            text = text.replace('confreres, and..</li>', '')
            for match in pattern.finditer(text):
                start = match.start()
                if start > 0 and text[start - 1] in word_endings:
                    self.fail(f"Found double period before tag in {path.name}: {text[start - 1:match.end()]}")

    def test_representative_dot_fixes(self):
        """Verify fixed representative dot contexts."""
        text_say = ''.join(self.source.bodies('say'))
        self.assertIn('about that.</li>', text_say)
        self.assertNotIn('about that..</li>', text_say)

        text_shoulder = ''.join(self.source.bodies('shoulder'))
        self.assertIn('confreres, and..</li>', text_shoulder)

        text_sock = ''.join(self.source.bodies('sock'))
        self.assertIn('socks off.</li>', text_sock)
        self.assertNotIn('socks off..</li>', text_sock)

        text_flash = ''.join(self.source.bodies('flash'))
        self.assertIn('William Yes. He <span class="colloinexa">flashes</span>', text_flash)
        self.assertNotIn('William Yes.. He', text_flash)

        text_tie = ''.join(self.source.bodies('tie'))
        self.assertIn('at least 12 months. Key move on cards.', text_tie)
        self.assertNotIn('at least 12 months.. Key move', text_tie)


if __name__ == '__main__':
    unittest.main()
