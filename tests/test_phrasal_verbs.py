from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PhrasalVerbsLookupTests(unittest.TestCase):
    def setUp(self):
        self.cards_path = ROOT / 'dictionary/entries-jumps/phrasal_verbs.txt'
        self.links_path = ROOT / 'dictionary/entries-links/phrasal_verb_links.txt'
        self.manifest_path = ROOT / 'dictionary/manifest.json'
        with open(self.manifest_path, 'r', encoding='utf-8') as f:
            manifest = json.load(f)
        self.all_keys = {r['key'] for c in manifest['chunks'] for r in c['records']}

    def parse_cards(self, path=None):
        path = path or self.cards_path
        self.assertTrue(path.is_file(), f'{path.name} must exist')
        cards = {}
        with path.open(encoding='utf-8') as f:
            text = f.read()
        for rec in text.split('</>\n'):
            if not rec.strip():
                continue
            lines = rec.split('\n', 1)
            key = lines[0].strip()
            body = lines[1].strip() if len(lines) > 1 else ''
            self.assertNotIn(key, cards, f'Duplicate card key: {key}')
            cards[key] = body
        return cards

    def parse_links(self):
        self.assertTrue(self.links_path.is_file(), 'phrasal_verb_links.txt must exist')
        links = {}
        with open(self.links_path, 'r', encoding='utf-8') as f:
            text = f.read()
        for rec in text.split('</>\n'):
            if not rec.strip():
                continue
            lines = rec.split('\n', 1)
            key = lines[0].strip()
            body = lines[1].strip() if len(lines) > 1 else ''
            self.assertNotIn(key, links, f'Duplicate link key: {key}')
            self.assertTrue(body.startswith('@@@LINK='), f'Link record must be @@@LINK: {key}')
            links[key] = body[len('@@@LINK='):].strip()
        return links

    def test_record_counts(self):
        cards = self.parse_cards()
        links = self.parse_links()
        # Exact counts after the strict-features batch (2026-12-12):
        # clipped/duplicate F2 cards deleted, preserved senses restored.
        self.assertEqual(len(cards), 2306, 'Phrasal-verb jump card count changed')
        self.assertEqual(len(links), 294, 'Phrasal-verb redirect count changed')

    def test_multi_reflines_merged_jump_cards(self):
        """Verify the phrasal verbs that contain multiple entry references on one card.

        'bring round' is NOT included: it is a crossref-only stub in the source HTML
        (no definition, only a tail cross-reference to bring around/round) and must be
        treated as a @@@LINK redirect, not an independent phrasal verb card.
        """
        cards = self.parse_cards()
        links = self.parse_links()
        multi_cards = {k: v for k, v in cards.items() if v.count('class="refline"') > 1}
        # run past lost its second (crossref) row in the strict-features
        # batch; the other multi-row cards gained their second sense row
        # there (add_sense_row into phrasal_verbs.txt).
        expected_keys = {
            'bring on', 'burn up', 'burst into', 'chase down', 'chase up',
            'come to', 'cut across', 'drill into', 'drop off', 'dump on',
            'enter into', 'fit in', 'fit into', 'go in', 'go under',
            'plunge into', 'pull on', 'stitch up', 'tear up', 'walk into',
            'watch over',
        }
        self.assertEqual(set(multi_cards.keys()), expected_keys)
        for k in expected_keys:
            self.assertEqual(cards[k].count('class="refline"'), 2, f'{k} must have exactly 2 reflines')

        # bring round is a crossref stub: must be a @@@LINK to bring around/round, not a card
        self.assertNotIn('bring round', cards)
        self.assertEqual(links.get('bring round'), 'bring around/round')

    def test_all_seven_tag_types(self):
        cards = self.parse_cards()

        # 1. registerlab (formal)
        self.assertIn('accede to', cards)
        self.assertIn('class="registerlab"', cards['accede to'])
        self.assertIn('formal', cards['accede to'])

        # 2. geo (British English)
        self.assertIn('ask after', cards)
        self.assertIn('class="geo"', cards['ask after'])
        self.assertIn('British English', cards['ask after'])

        # 3. variant ((also add something on something))
        self.assertIn('add on', cards)
        self.assertIn('class="variant"', cards['add on'])
        self.assertIn('add something on something', cards['add on'])

        # 4. brevariant (British English also fiddle about)
        self.assertIn('fiddle around', cards)
        self.assertIn('class="brevariant"', cards['fiddle around'])
        self.assertIn('fiddle about', cards['fiddle around'])

        # 5. amevariant (cash out American English)
        self.assertIn('cash up', cards)
        self.assertIn('class="amevariant"', cards['cash up'])
        self.assertIn('cash out', cards['cash up'])

        # 6. gram ([transitive])
        self.assertIn('delight in', cards)
        self.assertIn('class="gram"', cards['delight in'])
        self.assertIn('[transitive]', cards['delight in'])

        # 7. inflections (hove to)
        self.assertIn('heave to', cards)
        self.assertIn('class="inflections"', cards['heave to'])
        self.assertIn('hove to', cards['heave to'])

    def test_slash_redirects_and_cards(self):
        cards = self.parse_cards()
        links = self.parse_links()
        self.assertEqual(links.get('grub up'), 'grub up/out')
        self.assertEqual(links.get('grub out'), 'grub up/out')
        self.assertIn('grub up/out', cards)
        self.assertIn('get off', cards)

    def test_multi_word_slash_variants(self):
        """Regression test for multi-word slash variant alias generation and cross-target collision avoidance.

        Target Card            Expected Valid Alias    Buggy Alias / Wrong Target
        gang up on/against     gang up against         gang against (must not exist)
        coax out of/from       coax from               coax out from (must not exist)
        burst in on/upon       burst in upon           burst upon (must not point to burst in on/upon)
        bring down on/upon     bring down upon         bring upon (must not point to bring down on/upon)
        """
        cards = self.parse_cards()
        links = self.parse_links()

        # 1. gang up on/against: valid alias 'gang up against', buggy 'gang against' must not exist
        self.assertIn('gang up on/against', cards)
        self.assertEqual(links.get('gang up on'), 'gang up on/against')
        self.assertEqual(links.get('gang up against'), 'gang up on/against')
        self.assertNotIn('gang against', links)

        # 2. 'out of' and 'from' are alternatives; 'out' is not a shared particle.
        self.assertIn('coax out of/from', cards)
        shared_cards = self.parse_cards(self.cards_path.with_name('lookup_collisions.txt'))
        for alias, senses in (('coax out of', {1, 2, 4}), ('coax from', {2, 4})):
            with self.subTest(alias=alias):
                self.assertNotIn(alias, links)
                anchors = {int(s) for s in re.findall(r'_coax_s(\d+)"', shared_cards[alias])}
                self.assertEqual(anchors, senses)
        self.assertNotIn('coax out from', links)

        # 3. burst in on/upon: valid alias 'burst in upon', 'burst upon' must point to 'burst onto/upon/on', not 'burst in on/upon'
        self.assertIn('burst in on/upon', cards)
        self.assertEqual(links.get('burst in on'), 'burst in on/upon')
        self.assertEqual(links.get('burst in upon'), 'burst in on/upon')
        self.assertNotEqual(links.get('burst upon'), 'burst in on/upon')
        self.assertEqual(links.get('burst upon'), 'burst onto/upon/on')

        # 4. bring down on/upon: valid alias 'bring down upon', 'bring upon' must point to 'bring on/upon', not 'bring down on/upon'
        self.assertIn('bring down on/upon', cards)
        self.assertEqual(links.get('bring down on'), 'bring down on/upon')
        self.assertEqual(links.get('bring down upon'), 'bring down on/upon')
        self.assertNotEqual(links.get('bring upon'), 'bring down on/upon')
        self.assertEqual(links.get('bring upon'), 'bring on/upon')

    def test_no_circular_redirects(self):
        cards = self.parse_cards()
        links = self.parse_links()
        all_targets = set(cards.keys()).union(self.all_keys)
        for src, target in links.items():
            self.assertIn(target, all_targets, f'Link target {target} must exist as a card or manifest key')
            self.assertNotIn(target, links, f'Link target {target} must not be another redirect')

    def test_link_keys_do_not_conflict_with_manifest_keys(self):
        links = self.parse_links()
        conflicts = [k for k in links if k in self.all_keys]
        self.assertEqual(conflicts, [], 'Link redirect keys must not conflict with manifest keys')

    def test_html_structure_of_jump_cards(self):
        cards = self.parse_cards()
        css_text = (ROOT / 'dictionary/resources/LDOCE6EnEn.css').read_text(encoding='utf-8')
        self.assertIn('.phrvbref', css_text, 'LDOCE6EnEn.css must define .phrvbref')
        self.assertIn('.refline', css_text, 'LDOCE6EnEn.css must define .refline')

        for key, body in list(cards.items())[:100]:
            self.assertIn('<link rel="stylesheet" type="text/css" href="LDOCE6EnEn.css">', body)
            self.assertIn('<div class="entry">', body)
            self.assertIn('<div class="phrvbref">', body)
            self.assertIn('<div class="refline">', body)
            self.assertNotIn('style=', body, 'Jump cards must use pure CSS classes without inline styles')
            self.assertIn('<span class="crossref">', body)
            self.assertIn('href="entry://', body)
            self.assertIn('<span class="entryhead">', body)
            self.assertIn('</span><span class="neutral"> at </span>', body)
            self.assertIn('<span class="refhwd">', body)


if __name__ == '__main__':
    unittest.main()
