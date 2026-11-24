"""Content regressions for the editable dictionary source, one class per fixed bug."""
import functools
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from dictionary_tools import lookup_records
from content_test_source import source_for

PROJECT = ROOT / 'dictionary'


@functools.lru_cache(maxsize=1)
def _all_shard_texts(entries_dir_str: str) -> dict:
    """Read all part-*.txt shards once; cached for the lifetime of the test process."""
    entries_dir = Path(entries_dir_str)
    return {
        s.name: s.read_text(encoding='utf-8', errors='ignore')
        for s in sorted(entries_dir.glob('part-*.txt'))
    }


@functools.lru_cache(maxsize=1)
def _all_shard_bytes(entries_dir_str: str) -> dict:
    """Read all part-*.txt shards as bytes once; cached for the lifetime of the test process."""
    entries_dir = Path(entries_dir_str)
    return {
        s.name: s.read_bytes()
        for s in sorted(entries_dir.glob('part-*.txt'))
    }


def _entries_dir() -> str:
    return str(ROOT / 'dictionary' / 'entries')


def bodies(key):
    """Return the body (LF-joined source lines) of every record with this key."""
    return source_for(PROJECT).bodies(key)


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


class LlaTipExampleTests(unittest.TestCase):
    def test_tip_example_and_neighbor_in_each_record(self):
        expected = (
            '<span class="exp display">tip</span></span>\n'
            '<div class="content">\n'
            '<span class="def"> a simple but useful piece of advice about how to do something more easily or effectively</span><span class="neutral">: </span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>'
            "Here's a good tip: if you spill red wine on your carpet, pour salt on it to remove it.</span>"
            '<span class="thespropform">tip on</span><span class="neutral">: </span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>'
            'a leaflet containing some tips on how to take better photos</span></div></span>'
        )
        for key in ('advice', 'advise', 'counselling', 'guidance', 'recommendation', 'tip'):
            with self.subTest(key=key):
                records = bodies(key)
                self.assertEqual(len(records), 1)
                self.assertIn(expected, records[0])


class BackslashSymbolTests(unittest.TestCase):
    def test_main_definition_has_literal_backslash(self):
        records = bodies('backslash')
        self.assertEqual(len(records), 1)
        expected = (
            '<a name="6504937708254a64972bf4d4ccdfcc9d_backslash_s1"></a>\n'
            '<span class="sense"> \n'
            '<span class="def">a line (\\) used in writing to separate words, numbers, or letters</span>'
        )
        self.assertIn(expected, records[0])

    def test_thesaurus_symbols_in_all_copies(self):
        for key in ('ampersand', 'angle brackets', 'asterisk', 'backslash', 'punctuation mark', 'slash'):
            with self.subTest(key=key):
                records = bodies(key)
                self.assertEqual(len(records), 1)
                for word, symbol in (('backslash', '\\'), ('slash', '/')):
                    expected = (
                        f'<span class="exp display">{word}</span></span>\n'
                        '<div class="content">\n'
                        f'<span class="def"> a line {symbol} that is used to separate words, numbers, or letters</span></div></span>'
                    )
                    self.assertEqual(records[0].count(expected), 1, word)
                    if key == 'punctuation mark':
                        inline = (
                            f'<span class="exponent"><span class="exp display">{word}</span>\n'
                            f'<span class="def"> a line {symbol} that is used to separate words, numbers, or letters</span></span>'
                        )
                        self.assertEqual(records[0].count(inline), 1, word)


class LlaYourNewsTests(unittest.TestCase):
    def test_possessive_in_timing_example_and_neighbor(self):
        expected = (
            '<span class="exp display">come at the right time/come at a good time</span></span>\n'
            '<div class="content">\n'
            '<span class="def"> if something comes at the right time or comes at a good time, it happens when you need or want it to happen</span><span class="neutral">: </span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>'
            'I lost my job last month, so this offer has come at just the right time.</span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>'
            'Well, your news comes at a good time, Helen.</span></div></span>'
        )
        for key in ('moment', 'opportune', 'opportunely', 'time', 'timely', 'timing', 'well-timed'):
            with self.subTest(key=key):
                records = bodies(key)
                self.assertEqual(len(records), 2 if key == 'time' else 1)
                self.assertEqual(sum(body.count(expected) for body in records), 2 if key == 'time' else 1)


class PennsylvaniaDutchTests(unittest.TestCase):
    def test_correct_entry_and_no_misspelled_duplicate(self):
        records = bodies('Pennsylvania Dutch')
        self.assertEqual(len(records), 1)
        body = records[0]
        self.assertIn('<span class="deriv"><span>\u2014</span>Pennsylvania Dutch</span><span class="pos"> adjective</span>', body)
        self.assertIn('They are Protestants, and include the Amish and the Mennonites', body)
        for target in ('sound://hwd/bre/c/p028-000009625.mp3',
                       'sound://hwd/ame/c/p028-000009625.mp3',
                       '6504937708254a64972bf4d4ccdfcc9d_pennsylvania_dutch_the_s1'):
            self.assertIn(target, body)
        self.assertNotIn('Pennysylvania', body)
        self.assertEqual(lookup_records(PROJECT, 'Pennysylvania Dutch'), [])
        self.assertNotIn('\nPennysylvania Dutch\n', (PROJECT / 'entries/part-361.txt').read_text(encoding='utf-8'))


class DerivativeSingleCopyTests(unittest.TestCase):
    CASES = (
        ('billionth', 'billion'),
        ('Buddhist', 'Buddhism'),
        ('counter-revolutionary', 'counter-revolution'),
        ('cubist', 'cubism'),
        ('devolutionist', 'devolution'),
        ('dyscalculic', 'dyscalculia'),
        ('dyslexic', 'dyslexia'),
        ('existentialist', 'existentialism'),
        ('expansionist', 'expansionism'),
        ('expressionist', 'expressionism'),
        ('functionalist', 'functionalism'),
        ('garble', 'garbled'),
        ('globe-trotting', 'globetrotter'),
        ('hundredth', 'hundred'),
        ('imperialist', 'imperialism'),
        ('internationalist', 'internationalism'),
        ('isolationist', 'isolationism'),
        ('jobshare', 'job-sharing'),
        ('materialist', 'materialism'),
        ('meddling', 'meddle'),
        ('millionth', 'million'),
        ('minimalist', 'minimalism'),
        ('mung', 'munging'),
        ('philandering', 'philanderer'),
        ('plea bargain', 'plea bargaining'),
        ('pluralist', 'pluralism'),
        ('pointillist', 'pointillism'),
        ('postmodernist', 'postmodernism'),
        ('profiteer', 'profiteering'),
        ('proletarian', 'proletariat'),
        ('protectionist', 'protectionism'),
        ('revisionist', 'revisionism'),
        ('satanist', 'satanism'),
        ('sext', 'sexting'),
        ('spring-clean', 'spring-cleaning'),
        ('surrealist', 'surrealism'),
        ('syndicalist', 'syndicalism'),
        ('thousandth', 'thousand'),
        ('trillionth', 'trillion'),
        ('tsarist', 'tsarism'),
        ('wiretap', 'wiretapping'),
    )

    def test_one_complete_parent_copy_without_derivative_navigation(self):
        for key, parent_key in self.CASES:
            with self.subTest(key=key):
                records = bodies(key)
                self.assertEqual(len(records), 1)
                body = records[0].replace('\n', '')
                parents = bodies(parent_key)
                self.assertEqual(len(parents), 1)
                parent = parents[0].replace('\n', '')
                parent = re.sub(r'<a name="[^"]*_LDOCE6_[^"]+"></a>', '', parent)
                self.assertEqual(body.count(f'<span class="hwd">{parent_key}</span>'), 1)
                self.assertNotIn('class="chwd"', body)
                self.assertNotIn('_LDOCE6_', body)
                # Keep every sense, run-on, example and resource in the parent copy.
                self.assertEqual(body, parent)
                anchors = re.findall(r'<a name="([^"]+)"', body)
                self.assertEqual(len(anchors), len(set(anchors)))
                for target in re.findall(r'href="entry://#([^"]+)"', body):
                    self.assertIn(target, anchors)
                if key == 'thousandth':
                    for pos in ('adjective', 'noun'):
                        self.assertIn('<span class="deriv"><span>\u2014</span>thousandth</span>'
                                      f'<span class="pos"> {pos}</span>', body)
                    self.assertEqual(body.count('the thousandth anniversary of the founding of the city'), 1)


class AgeCollocationExampleTests(unittest.TestCase):
    def test_correct_example_in_every_age_collocation_copy(self):
        heading = '<span class="colloc collo">get to/reach/live to a particular age</span>'
        neighbor = 'One in three children here die before they reach the age of 5.'
        example = 'The number of people living to the age of 80 has doubled in the last fifty years.'
        for key, count in (('age', 2), ('get', 1), ('live', 3), ('particular', 2), ('reach', 2)):
            with self.subTest(key=key):
                records = bodies(key)
                self.assertEqual(len(records), 1)
                body = records[0]
                self.assertNotIn('living to to the age of 80', body)
                sections = body.split(heading)[1:]
                self.assertEqual(len(sections), count)
                for section in sections:
                    collocation = section.split('<span class="collocate">', 1)[0]
                    self.assertEqual(collocation.count(example), 1)
                    self.assertIn(neighbor, collocation)
                    self.assertLess(collocation.index(neighbor), collocation.index(example))


class RepeatedRaiseForthrightTests(unittest.TestCase):
    def test_raise_definition_and_examples(self):
        expected = (
            '<span class="exp display">raise</span></span>\n'
            '<div class="content">\n'
            '<span class="def"> if someone raises a tax, price, temperature etc, they increase it</span><span class="neutral">: </span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>The president should take the necessary steps of raising taxes and cutting public spending.</span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>All the major airlines have raised their fares.</span>'
        )
        keys = ('boost', 'double', 'increase', 'increased', 'increasing', 'jack',
                'maximization', 'maximize', 'push', 'put', 'quadruple', 'raise', 'triple')
        for key in keys:
            with self.subTest(key=key):
                records = bodies(key)
                self.assertEqual(sum(body.count(expected) for body in records), 2 if key == 'increase' else 1)

    def test_forthright_definition_and_examples(self):
        expected = (
            '<span class="exp display">forthright</span></span>\n'
            '<div class="content"><span class="registerlab"> formal</span>\n'
            '<span class="def"> saying exactly what you think, without being afraid of what other people will think</span><span class="neutral">: </span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>The opposition have not come up with a clear forthright statement of their policies.</span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>At times, Helena was a little too forthright.</span></div></span>'
        )
        keys = ('blunt', 'bluntness', 'candid', 'candidly', 'direct', 'forthright',
                'frank', 'frankness', 'honest', 'open', 'outspoken', 'outspokenly',
                'outspokenness', 'straight', 'upfront')
        for key in keys:
            with self.subTest(key=key):
                records = bodies(key)
                self.assertEqual(sum(body.count(expected) for body in records), 1)
                if key == 'honest':
                    inline = expected.replace('</span></span>\n<div class="content">', '</span>', 1)
                    inline = inline.replace('</div></span>', '</span>')
                    self.assertEqual(sum(body.count(inline) for body in records), 1)


class RepeatedLoyalBookingAffectionHeadTests(unittest.TestCase):
    def check_copies(self, cases, expected):
        for key, count in cases:
            with self.subTest(key=key):
                self.assertEqual(sum(body.count(expected) for body in bodies(key)), count)

    def test_loyal_definition_and_neighbor(self):
        expected = (
            '<span class="def"> supporting a particular person, party, set of beliefs, etc \u2013 used especially about someone you can trust and depend on to support you</span><span class="neutral">: </span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>a loyal friend</span>'
        )
        self.check_copies((('devoted', 1), ('devotedly', 1), ('faithful', 2), ('faithfulness', 2),
                           ('loyal', 1), ('loyally', 1), ('patriotic', 1), ('patriotism', 1),
                           ('staunch', 1), ('staunchly', 1), ('staunchness', 1),
                           ('steadfast', 1), ('steadfastly', 1), ('steadfastness', 1)), expected)

    def test_advance_booking_example_and_neighbor(self):
        expected = (
            '<li>For course details and <span class="nodeword">advance</span> booking forms contact:.</li>\n'
            '<li>However, Redmond and Manschreck acknowledged that they had not billed for or received any money for the <span class="nodeword">advance</span> planning.</li>'
        )
        self.check_copies((('advance', 1), ('book', 2), ('booking', 1), ('plan', 2),
                           ('planning', 1), ('warn', 1), ('warning', 2)), expected)

    def test_affection_examples_and_definition(self):
        expected = (
            '<span class="def"> a gentle feeling of love which makes you want to be kind to someone and show them that you love them \u2013 used especially about friends and members of your family</span><span class="neutral">: </span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>My mother never showed us any affection.</span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>Alison and I had been at school together, and I felt great affection for her.</span>'
        )
        self.check_copies((('affection', 1), ('crush', 1), ('devotion', 1), ('infatuation', 1),
                           ('love', 2), ('passion', 1), ('romance', 1)), expected)

    def test_bowed_head_example_and_gloss(self):
        expected = (
            '<span class="collgloss"><span class="neutral"> (=</span>look down<span class="neutral">)</span></span>\n'
            '<span class="example"><span class="neutral">\u00b7 </span>He bowed his head and tried not to look at her.</span>'
        )
        self.check_copies((('bend', 2), ('bow', 4), ('head', 2), ('low', 4), ('lower', 3),
                           ('lowered', 1), ('lowness', 1), ('your', 1)), expected)




class SpendthriftDefinitionTests(unittest.TestCase):
    """N003: spendthrift definition must not contain the ungrammatical 'they do cannot afford to'."""

    KEYS = ('big', 'extravagance', 'extravagant', 'extravagantly', 'spender', 'spendthrift')
    BAD = 'they do cannot afford to'
    GOOD = 'they cannot afford to'

    def test_bad_phrase_absent(self):
        for key in self.KEYS:
            with self.subTest(key=key):
                for body in bodies(key):
                    self.assertNotIn(self.BAD, body, f'Ungrammatical phrase found in key {key!r}')

    def test_good_phrase_present(self):
        total = sum(body.count(self.GOOD) for key in self.KEYS for body in bodies(key))
        self.assertEqual(total, 6)



class SignetDateExampleTests(unittest.TestCase):
    """N007: signet corpus example OCR error 'I I June' fixed to '11 June'."""

    KEY = 'signet'
    BAD = 'issued on I I June.'
    GOOD = 'issued on 11 June.'

    def test_bad_phrase_absent(self):
        for body in bodies(self.KEY):
            self.assertNotIn(self.BAD, body, f'OCR typo {self.BAD!r} found in key {self.KEY!r}')

    def test_good_phrase_present(self):
        total = sum(body.count(self.GOOD) for body in bodies(self.KEY))
        self.assertEqual(total, 1)



class FeedbackNeedExampleTests(unittest.TestCase):
    """N008: feedback collocation example grammar error 'give you want you want' fixed to 'give you what you want'."""

    KEY = 'feedback'
    BAD = 'give you want you want'
    GOOD = 'give you what you want'

    def test_bad_phrase_absent(self):
        for body in bodies(self.KEY):
            self.assertNotIn(self.BAD, body, f'Grammar typo {self.BAD!r} found in key {self.KEY!r}')

    def test_good_phrase_present(self):
        total = sum(body.count(self.GOOD) for body in bodies(self.KEY))
        self.assertEqual(total, 1)


class FulfilProphecySpellingTests(unittest.TestCase):
    """N011: fulfil phrase and sense 7 definition typo 'prophesy' fixed to 'prophecy'."""

    KEY = 'fulfil'
    BAD_PHRASE = 'fulfil a prophesy'
    BAD_DEF = 'if a <span class="nondv"><span class="refhwd">prophesy</span></span> is fulfilled'
    GOOD_PHRASE = 'fulfil a prophecy'
    GOOD_DEF = 'if a <span class="nondv"><span class="refhwd">prophecy</span></span> is fulfilled'

    def test_bad_prophesy_absent(self):
        for body in bodies(self.KEY):
            self.assertNotIn(self.BAD_PHRASE, body, f'Typo {self.BAD_PHRASE!r} found in key {self.KEY!r}')
            self.assertNotIn(self.BAD_DEF, body, f'Typo {self.BAD_DEF!r} found in key {self.KEY!r}')

    def test_good_prophecy_present(self):
        total_phrase = sum(body.count(self.GOOD_PHRASE) for body in bodies(self.KEY))
        self.assertEqual(total_phrase, 2)
        total_def = sum(body.count(self.GOOD_DEF) for body in bodies(self.KEY))
        self.assertEqual(total_def, 1)


class BrokenEntryLinksN010Tests(unittest.TestCase):
    """N010: entry:// hrefs with diacritic or &amp; entity mismatch caused dead links."""

    def _body_of_shard(self, shard_path):
        return (ROOT / shard_path).read_text(encoding='utf-8')

    def test_diacritic_links_corrected(self):
        cases = [
            ('dictionary/entries/part-314.txt', 'entry://\u00e0 la mode#', 'entry://a la mode#'),
            ('dictionary/entries/part-065.txt', 'entry://cr\u00e8me caramel#', 'entry://creme caramel#'),
            ('dictionary/entries/part-047.txt', 'entry://La Boh\u00e8me#', 'entry://La Boheme#'),
            ('dictionary/entries/part-289.txt', 'entry://Garc\u00eda Lorca', 'entry://Garcia Lorca'),
            ('dictionary/entries/part-300.txt', 'entry://Garc\u00eda M\u00e1rquez', 'entry://Garcia Marquez'),
            ('dictionary/entries/part-507.txt', 'entry://Kempis, Thomas \u00e0#', 'entry://Kempis, Thomas a#'),
            ('dictionary/entries/part-539.txt', 'entry://P\u00e9tain, Marshal Henri#', 'entry://Petain, Marshal Henri#'),
            ('dictionary/entries/part-331.txt', 'entry://Sinn F\u00e9in#', 'entry://Sinn Fein#'),
        ]
        for shard, bad, good in cases:
            with self.subTest(shard=shard):
                body = self._body_of_shard(shard)
                self.assertNotIn(bad, body, f'Bad link {bad!r} still present in {shard}')
                self.assertIn(good, body, f'Fixed link {good!r} not found in {shard}')

    def test_ampersand_entity_links_corrected(self):
        body = self._body_of_shard('dictionary/entries/part-399.txt')
        for bad in ('entry://R &amp; B#', 'entry://R &amp; D#', 'entry://R &amp; R#'):
            self.assertNotIn(bad, body, f'Bad link {bad!r} still present in part-399.txt')
        for good in ('entry://R & B#', 'entry://R & D#', 'entry://R & R#'):
            self.assertIn(good, body, f'Fixed link {good!r} not found in part-399.txt')


class EmptySecHeadingTagsN009Tests(unittest.TestCase):
    """N009: empty <span class="secheading"></span> tags across 13 shards."""

    SHARDS = (
        'dictionary/entries/part-005.txt',
        'dictionary/entries/part-009.txt',
        'dictionary/entries/part-019.txt',
        'dictionary/entries/part-032.txt',
        'dictionary/entries/part-139.txt',
        'dictionary/entries/part-202.txt',
        'dictionary/entries/part-237.txt',
        'dictionary/entries/part-254.txt',
        'dictionary/entries/part-393.txt',
        'dictionary/entries/part-429.txt',
        'dictionary/entries/part-499.txt',
        'dictionary/entries/part-504.txt',
        'dictionary/entries/part-547.txt',
    )
    EMPTY_TAG = '<span class="secheading"></span>'

    def test_no_empty_secheading_in_affected_shards(self):
        for shard_rel in self.SHARDS:
            with self.subTest(shard=shard_rel):
                content = (ROOT / shard_rel).read_text(encoding='utf-8')
                self.assertNotIn(self.EMPTY_TAG, content, f'Empty secheading tag still found in {shard_rel}')


class DescendantPollingStutterN006Tests(unittest.TestCase):
    """N006: repeated 'of polling because' stutter in descendant example."""

    SHARDS = (
        'dictionary/entries/part-128.txt',
        'dictionary/entries/part-134.txt',
    )
    BAD_PHRASE = 'because of polling because'
    GOOD_PHRASE = "I don't care for the practice of polling because it is"

    def test_descendant_stutter_removed(self):
        for shard_rel in self.SHARDS:
            with self.subTest(shard=shard_rel):
                content = (ROOT / shard_rel).read_text(encoding='utf-8')
                self.assertNotIn(self.BAD_PHRASE, content, f'Stutter phrase still in {shard_rel}')
                self.assertEqual(content.count(self.GOOD_PHRASE), 2, f'Expected 2 clean copies in {shard_rel}')


class SentenceInitialStutterN005BatchOneTests(unittest.TestCase):
    """N005 Batch 1: sentence-initial duplicated topic/header stutter (50 items across 37 shards)."""

    SAMPLE_CHECKS = (
        ('dictionary/entries/part-002.txt',
         '· </span>Carbon monoxide Carbon monoxide',
         '· </span>Carbon monoxide is a poisonous gas'),
        ('dictionary/entries/part-002.txt',
         '· </span>Mathematics Mathematics',
         '· </span>Mathematics is concerned essentially'),
        ('dictionary/entries/part-006.txt',
         '· </span>Adverbs Adverbs',
         '· </span>Adverbs <span class="colloinexa">describe</span>'),
        ('dictionary/entries/part-012.txt',
         '· </span>Archelaus Archelaus',
         '· </span>Archelaus, who was roughly contemporary'),
        ('dictionary/entries/part-014.txt',
         '· </span>Working Model Working Model',
         '· </span>Working Model is award-winning desktop based software'),
        ('dictionary/entries/part-025.txt',
         '· </span>Pupils with physical disabilities Pupils with physical disabilities',
         '· </span>Pupils with physical disabilities should in general have the same'),
        ('dictionary/entries/part-038.txt',
         '· </span>D 2 D 2',
         '· </span>D 2 shows the'),
        ('dictionary/entries/part-044.txt',
         '· </span>Toilet training Toilet training',
         '· </span>Toilet training covers three main areas'),
        ('dictionary/entries/part-071.txt',
         '· </span>Multiples Multiples',
         '· </span>Multiples are organisations with ten or more shops'),
        ('dictionary/entries/part-099.txt',
         '· </span>Aerobic activity Aerobic activity',
         '· </span>Aerobic activity is a form of training'),
        ('dictionary/entries/part-110.txt',
         '· </span>Hyphens Hyphens',
         '· </span>Hyphens, perhaps the'),
        ('dictionary/entries/part-128.txt',
         '· </span>Store cards Store cards',
         '· </span>Store cards do not'),
        ('dictionary/entries/part-130.txt',
         '· </span>Cost Cost',
         '· </span>Cost is usually the major'),
    )

    def test_batch_one_stutter_removed(self):
        for shard_rel, bad_fragment, good_fragment in self.SAMPLE_CHECKS:
            with self.subTest(shard=shard_rel, bad=bad_fragment):
                content = (ROOT / shard_rel).read_text(encoding='utf-8')
                self.assertNotIn(bad_fragment, content, f'Stutter fragment still in {shard_rel}')
                self.assertIn(good_fragment, content, f'Clean fragment not found in {shard_rel}')


class SentenceInitialStutterN005BatchTwoTests(unittest.TestCase):
    """N005 Batch 2: sentence-initial duplicated topic/header stutter (49 items, skipped A.A. Gill)."""

    SAMPLE_CHECKS = (
        ('dictionary/entries/part-132.txt',
         '· </span>Groups Groups',
         '· </span>Groups, like the people that comprise them'),
        ('dictionary/entries/part-132.txt',
         '· </span>Pupils with impaired vision Pupils with impaired vision',
         '· </span>Pupils with impaired vision will obviously'),
        ('dictionary/entries/part-139.txt',
         '· </span>Smoking Smoking',
         '· </span>Smoking, of either cigarettes'),
        ('dictionary/entries/part-144.txt',
         '· </span>Chrys Chrys',
         '· </span>Chrys recommends a'),
        ('dictionary/entries/part-160.txt',
         '· </span>Stress and trauma Stress and trauma',
         '· </span>Stress and trauma are'),
        ('dictionary/entries/part-168.txt',
         '· </span>Auctions Auctions',
         '· </span>Auctions offer the'),
        ('dictionary/entries/part-168.txt',
         '· </span>Giulianova Giulianova',
         '· </span>Giulianova is an'),
        ('dictionary/entries/part-171.txt',
         '· </span>Catastrophic fragmentation Catastrophic fragmentation',
         '· </span>Catastrophic fragmentation is a likely means'),
        ('dictionary/entries/part-196.txt',
         '· </span>Background noise Background noise',
         '· </span>Background noise preventing speech reception'),
        ('dictionary/entries/part-218.txt',
         '· </span>Primary Primary',
         '· </span>Primary publishing remains'),
        ('dictionary/entries/part-224.txt',
         '· </span>Cultural differences Cultural differences',
         '· </span>Cultural differences are often the'),
        # Confirm A.A. Gill was NOT changed (intentionally skipped)
        ('dictionary/entries/part-179.txt',
         '· </span>A A Gill',
         ''),
    )

    def test_batch_two_stutter_removed(self):
        for shard_rel, bad_fragment, good_fragment in self.SAMPLE_CHECKS:
            with self.subTest(shard=shard_rel, bad=bad_fragment):
                content = (ROOT / shard_rel).read_text(encoding='utf-8')
                if bad_fragment == '· </span>A A Gill':
                    # This was intentionally skipped – should still be present
                    self.assertIn(bad_fragment, content, f'A A Gill should be preserved in {shard_rel}')
                else:
                    self.assertNotIn(bad_fragment, content, f'Stutter fragment still in {shard_rel}')
                    if good_fragment:
                        self.assertIn(good_fragment, content, f'Clean fragment not found in {shard_rel}')


class SentenceInitialStutterN005BatchThreeTests(unittest.TestCase):
    """N005 Batch 3: sentence-initial duplicated topic/header stutter (47 items fixed,
    skipped: Ce Ce idx=100, Chrys Chrys idx=111, Gordon Gordon idx=126)."""

    SAMPLE_CHECKS = (
        # (shard_rel, bad_fragment, good_fragment_or_empty)
        ('dictionary/entries/part-235.txt',
         '· </span>Wallingford Wallingford',
         '· </span>Wallingford '),
        ('dictionary/entries/part-242.txt',
         '· </span>Gastric varices Gastric varices',
         '· </span>Gastric varices '),
        ('dictionary/entries/part-243.txt',
         '· </span>Humour Humour',
         '· </span>Humour '),
        ('dictionary/entries/part-250.txt',
         '· </span>Unemployment Unemployment',
         '· </span>Unemployment '),
        ('dictionary/entries/part-251.txt',
         '· </span>Instruction Instruction',
         '· </span>Instruction '),
        ('dictionary/entries/part-258.txt',
         '· </span>Restrictive practices Restrictive practices',
         '· </span>Restrictive practices, in the form'),
        ('dictionary/entries/part-268.txt',
         '· </span>Shocked Shocked',
         '· </span>Shocked '),
        ('dictionary/entries/part-299.txt',
         '· </span>Hyphens Hyphens',
         '· </span>Hyphens, perhaps'),
        ('dictionary/entries/part-299.txt',
         '· </span>Secondary data Secondary data',
         '· </span>Secondary data '),
        ('dictionary/entries/part-301.txt',
         '· </span>Econometrics Econometrics',
         '· </span>Econometrics '),
        ('dictionary/entries/part-302.txt',
         '· </span>Price competition Price competition',
         '· </span>Price competition '),
        ('dictionary/entries/part-311.txt',
         '· </span>Archelaus Archelaus',
         '· </span>Archelaus, who was roughly'),
        ('dictionary/entries/part-313.txt',
         '· </span>Problem people Problem people',
         '· </span>Problem people '),
        ('dictionary/entries/part-316.txt',
         '· </span>Kant Kant',
         '· </span>Kant '),
        ('dictionary/entries/part-331.txt',
         '· </span>St Gilgen St Gilgen',
         '· </span>St Gilgen '),
        ('dictionary/entries/part-347.txt',
         '· </span>Win-win Win-win',
         '· </span>Win-win '),
        # Preserved proper double-names (intentionally skipped)
        ('dictionary/entries/part-234.txt',
         '· </span>Ce Ce',
         ''),  # presence check below
        ('dictionary/entries/part-267.txt',
         '· </span>Chrys Chrys',
         ''),  # presence check below
        ('dictionary/entries/part-301.txt',
         '· </span>Gordon Gordon',
         ''),  # presence check below
    )

    # Proper names that must still be present (skipped intentionally)
    PRESERVED_DOUBLES = {
        'dictionary/entries/part-234.txt': '· </span>Ce Ce',
        'dictionary/entries/part-267.txt': '· </span>Chrys Chrys',
        'dictionary/entries/part-301.txt': '· </span>Gordon Gordon',
    }

    def test_batch_three_stutter_removed(self):
        for shard_rel, bad_fragment, good_fragment in self.SAMPLE_CHECKS:
            if shard_rel in self.PRESERVED_DOUBLES and bad_fragment == self.PRESERVED_DOUBLES[shard_rel]:
                # Intentionally skipped – should still be present
                content = (ROOT / shard_rel).read_text(encoding='utf-8')
                self.assertIn(bad_fragment, content,
                              f'Preserved double-name should still exist in {shard_rel}')
            else:
                with self.subTest(shard=shard_rel, bad=bad_fragment):
                    content = (ROOT / shard_rel).read_text(encoding='utf-8')
                    self.assertNotIn(bad_fragment, content,
                                     f'Stutter fragment still present in {shard_rel}')
                    if good_fragment:
                        self.assertIn(good_fragment, content,
                                      f'Clean fragment not found in {shard_rel}')


class SentenceInitialStutterN005BatchFourTests(unittest.TestCase):
    """N005 Batch 4: sentence-initial duplicated topic/header stutter (50 items fixed)."""

    SAMPLE_CHECKS = (
        ('dictionary/entries/part-356.txt',
         '· </span>Employee trusts Employee trusts',
         '· </span>Employee trusts have increased'),
        ('dictionary/entries/part-362.txt',
         '· </span>Crying Crying',
         '· </span>Crying is a'),
        ('dictionary/entries/part-365.txt',
         '· </span>Kant Kant',
         '· </span>Kant\'s <span class="colloinexa">moral philosophy</span>'),
        ('dictionary/entries/part-366.txt',
         '· </span>Benzodiazepines Benzodiazepines',
         '· </span>Benzodiazepines '),
        ('dictionary/entries/part-374.txt',
         '· </span>Carbon monoxide Carbon monoxide',
         '· </span>Carbon monoxide '),
        ('dictionary/entries/part-380.txt',
         '· </span>Meetings Meetings',
         '· </span>Meetings '),
        ('dictionary/entries/part-385.txt',
         '· </span>Valtr Komarek Valtr Komarek',
         '· </span>Valtr Komarek, aged 59'),
        ('dictionary/entries/part-420.txt',
         '· </span>Two point perspective Two point perspective',
         '· </span>Two point perspective '),
        ('dictionary/entries/part-422.txt',
         '· </span>Strawberry and the Sensations Strawberry and the Sensations',
         '· </span>Strawberry and the Sensations are a'),
        ('dictionary/entries/part-463.txt',
         '· </span>Working Model Working Model',
         '· </span>Working Model is award-winning'),
        ('dictionary/entries/part-466.txt',
         '· </span>Pierry Pierry',
         '· </span>Pierry, once a separate village'),
        ('dictionary/entries/part-486.txt',
         '· </span>Pierry Pierry',
         '· </span>Pierry, once a separate village'),
        ('dictionary/entries/part-499.txt',
         '· </span>Pupils with physical disabilities Pupils with physical disabilities',
         '· </span>Pupils with physical disabilities '),
        ('dictionary/entries/part-501.txt',
         '· </span>Tropic Marin Tropic Marin',
         '· </span>Tropic Marin\'s philosophy'),
    )

    def test_batch_four_stutter_removed(self):
        for shard_rel, bad_fragment, good_fragment in self.SAMPLE_CHECKS:
            with self.subTest(shard=shard_rel, bad=bad_fragment):
                content = (ROOT / shard_rel).read_text(encoding='utf-8')
                self.assertNotIn(bad_fragment, content,
                                 f'Stutter fragment still present in {shard_rel}')
                if good_fragment:
                    self.assertIn(good_fragment, content,
                                  f'Clean fragment not found in {shard_rel}')


class SentenceInitialStutterN005BatchFiveTests(unittest.TestCase):
    """N005 Batch 5 (final batch): sentence-initial duplicated topic/header stutter (32 items fixed)."""

    SAMPLE_CHECKS = (
        ('dictionary/entries/part-503.txt',
         '· </span>Rooms Rooms',
         '· </span>Rooms in both hotels'),
        ('dictionary/entries/part-504.txt',
         '· </span>Textual criticism Textual criticism',
         '· </span>Textual criticism is concerned'),
        ('dictionary/entries/part-505.txt',
         '· </span>Collage Collage',
         '· </span>Collage work with paper'),
        ('dictionary/entries/part-507.txt',
         '· </span>Anaxagoras Anaxagoras',
         '· </span>Anaxagoras\' view of the universe'),
        ('dictionary/entries/part-517.txt',
         '· </span>Rawcliffe Rawcliffe',
         '· </span>Rawcliffe can '),
        ('dictionary/entries/part-537.txt',
         '· </span>Completion accounts Completion accounts',
         '· </span>Completion accounts will usually'),
        ('dictionary/entries/part-540.txt',
         '· </span>Garda Garda',
         '· </span>Garda is a charming '),
        ('dictionary/entries/part-548.txt',
         '· </span>Altdorf Altdorf',
         '· </span>Altdorf is the capital'),
        ('dictionary/entries/part-554.txt',
         '· </span>Commas Commas',
         '· </span>Commas are perhaps'),
        ('dictionary/entries/part-562.txt',
         '· </span>Thrush Thrush',
         '· </span>Thrush is caused by'),
    )

    def test_batch_five_stutter_removed(self):
        for shard_rel, bad_fragment, good_fragment in self.SAMPLE_CHECKS:
            with self.subTest(shard=shard_rel, bad=bad_fragment):
                content = (ROOT / shard_rel).read_text(encoding='utf-8')
                self.assertNotIn(bad_fragment, content,
                                 f'Stutter fragment still present in {shard_rel}')
                if good_fragment:
                    self.assertIn(good_fragment, content,
                                  f'Clean fragment not found in {shard_rel}')


class EtonianDerivativeH01Tests(unittest.TestCase):
    """H01: Etonian derivative displayed as 'ian' in Eton (part-166) and ian (part-243), with key and anchor corrected."""

    TARGET_SHARDS = ('dictionary/entries/part-166.txt', 'dictionary/entries/part-243.txt')
    BAD_FRAGMENT = '<span class="deriv"><span>—</span>ian</span>'
    GOOD_FRAGMENT = '<span class="deriv"><span>—</span>Etonian</span>'
    PRON_FRAGMENT = '<span class="pron">iːˈtəʊniən</span>'
    BAD_ANCHOR = 'LDOCE6_ian_1'
    GOOD_ANCHOR = 'LDOCE6_Etonian_1'

    def test_etonian_derivative_corrected(self):
        for shard_rel in self.TARGET_SHARDS:
            with self.subTest(shard=shard_rel):
                content = (ROOT / shard_rel).read_text(encoding='utf-8')
                self.assertNotIn(self.BAD_FRAGMENT, content, f'Truncated derivative still in {shard_rel}')
                self.assertIn(self.GOOD_FRAGMENT, content, f'Corrected Etonian derivative missing from {shard_rel}')
                self.assertIn(self.PRON_FRAGMENT, content, f'Etonian pronunciation missing from {shard_rel}')

    def test_etonian_key_and_anchor_corrected(self):
        part243 = (ROOT / 'dictionary/entries/part-243.txt').read_text(encoding='utf-8')
        self.assertNotIn(self.BAD_ANCHOR, part243, 'Stale LDOCE6_ian_1 anchor still present in part-243.txt')
        self.assertIn(self.GOOD_ANCHOR, part243, 'Corrected LDOCE6_Etonian_1 anchor missing from part-243.txt')

        etonian_records = lookup_records(PROJECT, 'Etonian')
        self.assertEqual(len(etonian_records), 1, 'Lookup for Etonian should return exactly one record')
        self.assertEqual(etonian_records[0]['id'], 'r022361')
        self.assertEqual(etonian_records[0]['file'], 'entries/part-243.txt')

        ian_records = lookup_records(PROJECT, 'ian')
        self.assertEqual(len(ian_records), 0, 'Lookup for ian should not return any records')


class LexvarLeadingSlashTests(unittest.TestCase):
    """Rule 69 / README TODO 14: leading slash must be absent in lexvar spans.

    <span class="lexvar">/word</span> was a systematic import artefact.
    After the fix, no shard may contain the pattern.
    """

    def test_no_leading_slash_in_lexvar(self):
        pattern = re.compile(r'<span class="lexvar">/')
        shards = _all_shard_texts(_entries_dir())
        offenders = [name for name, text in shards.items() if pattern.search(text)]
        self.assertEqual(
            offenders,
            [],
            'Leading slash found in <span class="lexvar"> in shards: '
            + ', '.join(offenders),
        )


class LittlewordsFormatTests(unittest.TestCase):
    """Littlewords in thespropform: must have leading space in source and uppercase in CSS."""

    def test_no_unspaced_littlewords(self):
        # Use bytes.find + single-char check instead of a leading negated-class
        # regex, which cannot prefix-skip and scans every character (~69 s on
        # 565 shards).  bytes.find uses Boyer-Moore and runs in ~1 s.
        tag = b'<span class="littlewords">'
        tag_len = len(tag)
        offenders = []
        for name, raw in _all_shard_bytes(_entries_dir()).items():
            if tag not in raw:
                continue
            pos = 0
            while True:
                idx = raw.find(tag, pos)
                if idx == -1:
                    break
                if idx > 0 and raw[idx - 1:idx] not in (b' ', b'\t', b'\r', b'\n', b'>'):
                    offenders.append(name)
                    break
                pos = idx + tag_len
        self.assertEqual(
            offenders,
            [],
            'Unspaced <span class="littlewords"> found in shards: '
            + ', '.join(offenders),
        )

    def test_css_littlewords_uppercase(self):
        css_file = ROOT / 'dictionary' / 'resources' / 'LDOCE6EnEn.css'
        css_text = css_file.read_text(encoding='utf-8')
        self.assertIn('.thespropform .littlewords{font-weight:normal;text-transform:uppercase;font-size:70%}', css_text)

    def test_lla_unmatched_parens_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        offenders = []
        for name, text in shards.items():
            if '(=(=decide where a boundary will be' in text:
                offenders.append((name, '(=(=decide where a boundary will be'))
            if 'more than 9 and less than 100)<span class="neutral">)</span>' in text:
                offenders.append((name, 'more than 9 and less than 100)'))
            if 'more people can read there than anywhere else in the world)<span class="neutral">)</span>' in text:
                offenders.append((name, 'more people can read...world)'))
        self.assertEqual(offenders, [], f'Found LLA unmatched parens errata in shards: {offenders}')


class LLASpellingErrataTests(unittest.TestCase):
    """Regression test for LLA spelling errata fixes (SP-01, SP-04)."""

    def test_sp01_agression_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        target_shards = [
            'part-009.txt', 'part-013.txt', 'part-023.txt', 'part-025.txt',
            'part-260.txt', 'part-338.txt', 'part-400.txt', 'part-483.txt'
        ]
        offenders = [name for name, text in shards.items()
                     if 'armed/foreign/military etc agression' in text]
        for name in target_shards:
            self.assertIn('armed/foreign/military etc aggression', shards[name],
                          f'Corrected aggression missing in {name}')
        self.assertEqual(offenders, [], f'Found uncorrected "agression" in shards: {offenders}')

    def test_sp04_defense_laywer_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        target_shards = [
            'part-004.txt', 'part-108.txt', 'part-124.txt', 'part-266.txt',
            'part-267.txt', 'part-276.txt', 'part-390.txt', 'part-521.txt',
            'part-557.txt'
        ]
        offenders = [name for name, text in shards.items() if 'defense laywer' in text]
        for name in target_shards:
            self.assertIn('defense lawyer', shards[name],
                          f'Corrected defense lawyer missing in {name}')
        self.assertEqual(offenders, [], f'Found uncorrected "defense laywer" in shards: {offenders}')

    def test_sp02_aquitted_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        target_shards = ['part-009.txt', 'part-025.txt']
        offenders = [name for name, text in shards.items()
                     if 'were aquitted of all charges' in text]
        for name in target_shards:
            self.assertIn('were acquitted of all charges', shards[name],
                          f'Corrected acquitted missing in {name}')
        self.assertEqual(offenders, [], f'Found uncorrected "aquitted" in shards: {offenders}')

    def test_sp03_completly_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        target_shards = ['part-073.txt', 'part-319.txt', 'part-417.txt', 'part-494.txt', 'part-536.txt']
        offenders = [name for name, text in shards.items() if 'completly different' in text]
        for name in target_shards:
            self.assertIn('completely different', shards[name],
                          f'Corrected completely missing in {name}')
        self.assertEqual(offenders, [], f'Found uncorrected "completly" in shards: {offenders}')

    def test_sp21_somethingor_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        target_shards = [
            'part-025.txt', 'part-243.txt', 'part-343.txt', 'part-441.txt',
            'part-507.txt', 'part-540.txt', 'part-552.txt'
        ]
        offenders = [name for name, text in shards.items() if 'somethingor' in text]
        for name in target_shards:
            self.assertIn('think something or someone', shards[name],
                          f'Corrected "something or" missing in {name}')
        self.assertEqual(offenders, [], f'Found uncorrected "somethingor" in shards: {offenders}')

    def test_sp22_ofsb_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        target_shards = ['part-169.txt', 'part-270.txt', 'part-512.txt']
        offenders = [name for name, text in shards.items() if 'ofsb' in text]
        for name in target_shards:
            self.assertIn('take it out of somebody/do somebody in', shards[name],
                          f'Corrected "of somebody" missing in {name}')
        self.assertEqual(offenders, [], f'Found uncorrected "ofsb" in shards: {offenders}')

    def test_rp01_through_rp05_reduplications_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        patterns = [
            'however however adj/adv',
            'taste taste adjective',
            'adjective thing thing',
            'noun thing thing',
            'feel feel adjective',
        ]
        offenders = [
            (name, pat)
            for name, text in shards.items()
            for pat in patterns
            if pat in text
        ]
        self.assertEqual(offenders, [], f'Found uncorrected reduplications in shards: {offenders}')

    def test_rp06_early_break_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        target_shards = ['part-080.txt', 'part-152.txt', 'part-357.txt']
        offenders = [name for name, text in shards.items() if 'early-break' in text]
        for name in target_shards:
            self.assertIn('taking an early break from their', shards[name],
                          f'Corrected "early break" missing in {name}')
        self.assertEqual(offenders, [], f'Found uncorrected "early-break" in shards: {offenders}')

    def test_sp05_through_sp11_spelling_errata_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        typos = ['critize', 'widepread', "vistors'", 'informaion', 'poeple', 'managd', 'revisting']
        offenders = [
            (name, typo)
            for name, text in shards.items()
            for typo in typos
            if typo in text
        ]
        self.assertEqual(offenders, [], f'Found uncorrected typos in shards: {offenders}')

    def test_sp12_through_sp20_spelling_errata_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        typos = [
            'harrassment', 'Harrassment', 'compamy', 'braod', 'attourney',
            'scrurrying', 'obained', 'frightrened', 'aggresssion', 'chariman'
        ]
        offenders = [
            (name, typo)
            for name, text in shards.items()
            for typo in typos
            if typo in text
        ]
        self.assertEqual(offenders, [], f'Found uncorrected typos in shards: {offenders}')

    def test_ar01_through_ar05_articles_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        patterns = [
            'Even a expert',
            'giving a example',
            "he's a old pro",
            'has a only a relatively',
            'in an friendly/angry/embarrassed etc tone',
        ]
        offenders = [
            (name, pat)
            for name, text in shards.items()
            for pat in patterns
            if pat in text
        ]
        self.assertEqual(offenders, [], f'Found uncorrected article errors in shards: {offenders}')

    def test_gr01_gr02_grammar_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        entries_dir = Path(_entries_dir())
        unwanted = [
            'suffering for the effects of too much alcohol',
            'use this at the end of letter to members',
        ]
        offenders = [
            (name, pat)
            for name, text in shards.items()
            for pat in unwanted
            if pat in text
        ]
        self.assertEqual(offenders, [], f'Found uncorrected grammar errors in shards: {offenders}')
        # Verify corrections exist
        self.assertIn('suffering from the effects of too much alcohol', (entries_dir / 'part-121.txt').read_text(encoding='utf-8'))
        self.assertIn('use this at the end of letters to members of your family, close friends etc', (entries_dir / 'part-039.txt').read_text(encoding='utf-8'))

    def test_ca01_through_ca03_capitalization_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        entries_dir = Path(_entries_dir())
        unwanted = [
            'if you had followed my instructions, none of this would have happened.',
            "the president's political enemies were quick to denounce him.",
            "we'll pencil May 15 in as a reserve date.",
        ]
        offenders = [
            (name, pat)
            for name, text in shards.items()
            for pat in unwanted
            if pat in text
        ]
        self.assertEqual(offenders, [], f'Found uncorrected capitalization errors in shards: {offenders}')
        # Verify corrections exist
        self.assertIn('If you had followed my instructions, none of this would have happened.', (entries_dir / 'part-003.txt').read_text(encoding='utf-8'))
        self.assertIn("The president's political enemies were quick to denounce him.", (entries_dir / 'part-161.txt').read_text(encoding='utf-8'))
        self.assertIn("We'll pencil May 15 in as a reserve date.", (entries_dir / 'part-360.txt').read_text(encoding='utf-8'))


class UnicodeBomTests(unittest.TestCase):
    """Ensure no invisible Unicode BOM characters (U+FEFF) exist in dictionary entry shards."""

    def test_no_unicode_bom_in_entry_shards(self):
        shards = _all_shard_bytes(_entries_dir())
        offenders = [name for name, raw in shards.items() if b'\xef\xbb\xbf' in raw]
        self.assertEqual(offenders, [], f'Found Unicode BOM (U+FEFF) in shards: {offenders}')

    def test_previously_affected_entries_clean(self):
        entries_dir = ROOT / 'dictionary' / 'entries'
        self.assertIn('mobile phone</span></span> uses when it is in a different country',
                      (entries_dir / 'part-120.txt').read_text(encoding='utf-8'))
        self.assertIn("areas of fat or muscle on a man's chest that look like breasts</span><span class=\"syn\">",
                      (entries_dir / 'part-316.txt').read_text(encoding='utf-8'))
        self.assertIn('a shop where you can have your nails made more attractive</span><span class="syn">',
                      (entries_dir / 'part-323.txt').read_text(encoding='utf-8'))
        self.assertIn('carbon neutral</span></span></span><span class="neutral">: </span>',
                      (entries_dir / 'part-338.txt').read_text(encoding='utf-8'))
        self.assertIn('show disapproval</span></span><span class="tail">',
                      (entries_dir / 'part-377.txt').read_text(encoding='utf-8'))
        self.assertIn('flash memory</span></span> to store information',
                      (entries_dir / 'part-509.txt').read_text(encoding='utf-8'))
        self.assertIn('recession</span></span>, and then twice begins to get better',
                      (entries_dir / 'part-522.txt').read_text(encoding='utf-8'))


class CorpusPunctuationTypoTests(unittest.TestCase):
    """Punctuation, quotes, encoding, and possessive corrections across corpus examples."""

    def test_single_quote_mismatches_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        unwanted = ['"Paris, Texas\'', '"empire\'']
        offenders = [(name, pat) for name, text in shards.items() for pat in unwanted if pat in text]
        self.assertEqual(offenders, [], f'Found uncorrected quote mismatches: {offenders}')
        self.assertIn('Movies like "Paris, Texas" have become modern', shards['part-081.txt'])
        self.assertIn('The term "empire" is often <span class="nodeword">loosely</span> applied', shards['part-289.txt'])

    def test_missing_open_quote_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        unwanted = ['"I\'m off to work." Alright,']
        offenders = [(name, pat) for name, text in shards.items() for pat in unwanted if pat in text]
        self.assertEqual(offenders, [], f'Found uncorrected missing open quotes: {offenders}')
        for part in ('part-212.txt', 'part-227.txt', 'part-341.txt'):
            self.assertIn('"I\'m off to work." "Alright, have a <span class="nodeword">good</span> one."', shards[part])

    def test_latex_style_quotes_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        offenders = [name for name, text in shards.items() if '``' in text]
        self.assertEqual(offenders, [], f'Found uncorrected LaTeX `` quotes in shards: {offenders}')

    def test_encoding_errors_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        unwanted = ['D"rrie', 'Bj"rn']
        offenders = [(name, pat) for name, text in shards.items() for pat in unwanted if pat in text]
        self.assertEqual(offenders, [], f'Found uncorrected encoding errors: {offenders}')
        self.assertIn('Dörrie is an important director in German', shards['part-079.txt'])
        self.assertIn('Former tennis <span class="nodeword">star</span> Björn Borg also attended', shards['part-475.txt'])

    def test_possessives_fixed(self):
        shards = _all_shard_texts(_entries_dir())
        unwanted = [
            "womens' clothes",
            "womens' <span class=\"colloinexa\">basketball team</span>",
            "his mens' <span class=\"nodeword\">adulation</span>",
            "his mens' adulation",
            "to the mens' identity",
            "along with the childrens ward,",
            "birth of its' modern",
            "whos suffered head injuries",
            "he didnt chuck them in",
        ]
        offenders = [(name, pat) for name, text in shards.items() for pat in unwanted if pat in text]
        self.assertEqual(offenders, [], f'Found uncorrected possessive errors: {offenders}')
        self.assertIn("in women's clothes.", shards['part-176.txt'])
        self.assertIn("women's <span class=\"colloinexa\">basketball team</span>", shards['part-500.txt'])
        self.assertIn("reaction to his men's <span class=\"nodeword\">adulation</span>", shards['part-007.txt'])
        self.assertIn("reaction</span> to his men's adulation.", shards['part-403.txt'])
        self.assertIn("to the men's identity", shards['part-085.txt'])
        self.assertIn("along with the children's ward,", shards['part-301.txt'])
        self.assertIn("birth of its modern", shards['part-375.txt'])
        self.assertIn("Watson, 27, who's suffered head injuries", shards['part-388.txt'])
        self.assertIn("he didn't chuck them in and hope for the best.", shards['part-045.txt'])

    def test_part102_spend_to_spent(self):
        shards = _all_shard_texts(_entries_dir())
        self.assertNotIn("she wanted the money to be spend on local children's facilities.", shards['part-102.txt'])
        self.assertIn("she wanted the money to be spent on local children's facilities.", shards['part-102.txt'])

    def test_grammar_and_typo_fixes_20261123(self):
        shards = _all_shard_texts(_entries_dir())
        lla_text = (ROOT / 'dictionary' / 'lla' / 'extracted_lla.txt').read_text(encoding='utf-8')

        # 1. These decision -> These decisions
        self.assertEqual(
            [name for name, text in shards.items() if 'These decision now seem misguided' in text],
            []
        )
        for name in ['part-164.txt', 'part-175.txt', 'part-312.txt', 'part-313.txt', 'part-561.txt', 'part-562.txt']:
            self.assertIn('These decisions now seem misguided', shards[name], f'Missing in {name}')
        self.assertNotIn('These decision now seem misguided', lla_text)
        self.assertIn('These decisions now seem misguided', lla_text)

        # 2. something it not likely -> something is not likely
        self.assertEqual(
            [name for name, text in shards.items() if 'something it not likely to be successful' in text],
            []
        )
        for name in ['part-030.txt', 'part-212.txt', 'part-245.txt', 'part-254.txt', 'part-314.txt', 'part-511.txt']:
            self.assertIn('something is not likely to be successful', shards[name], f'Missing in {name}')
        self.assertNotIn('something it not likely to be successful', lla_text)
        self.assertIn('something is not likely to be successful', lla_text)

        # 3. so that is not satisfactory -> so that it is not satisfactory
        self.assertEqual(
            [name for name, text in shards.items() if 'so that is not satisfactory or definite in either way' in text],
            []
        )
        for name in ['part-327.txt', 'part-331.txt', 'part-332.txt']:
            self.assertIn('so that it is not satisfactory or definite in either way', shards[name], f'Missing in {name}')
        self.assertNotIn('so that is not satisfactory or definite in either way', lla_text)
        self.assertIn('so that it is not satisfactory or definite in either way', lla_text)

        # 4. so that is all finished -> so that it is all finished
        self.assertEqual(
            [name for name, text in shards.items() if 'so that is all finished' in text],
            []
        )
        for name in ['part-092.txt', 'part-095.txt', 'part-182.txt', 'part-183.txt']:
            self.assertIn('so that it is all finished', shards[name], f'Missing in {name}')

    def test_content_bug_fixes_20261123_batch2(self):
        """Regression test for comparative, pronoun/preposition drop, and typo fixes."""
        entries_dir = Path("dictionary/entries")
        shards = {}
        for shard_path in sorted(entries_dir.glob("part-*.txt")):
            shards[shard_path.name] = shard_path.read_text(encoding="utf-8")

        # 1. worse that someone hoped -> worse than someone hoped
        self.assertEqual(
            [name for name, text in shards.items() if 'worse that someone hoped or expected' in text],
            []
        )
        for name in ['part-038.txt', 'part-170.txt', 'part-175.txt', 'part-449.txt']:
            self.assertIn('worse than someone hoped or expected', shards[name], f'Missing in {name}')

        # 2. In less that 12 weeks -> In less than 12 weeks
        self.assertEqual(
            [name for name, text in shards.items() if 'In less that 12 weeks' in text],
            []
        )
        self.assertIn('In less than 12 weeks', shards['part-130.txt'])

        # 3. nothing less that a massive defeat -> nothing less than a massive defeat
        self.assertEqual(
            [name for name, text in shards.items() if 'nothing less that a massive defeat' in text],
            []
        )
        self.assertIn('nothing less than a massive defeat', shards['part-469.txt'])

        # 4. greater that those available -> greater than those available
        self.assertEqual(
            [name for name, text in shards.items() if 'greater that those' in text],
            []
        )
        for name in ['part-234.txt', 'part-235.txt']:
            self.assertIn('greater than those', shards[name], f'Missing in {name}')

        # 5. worse that ever -> worse than ever
        self.assertEqual(
            [name for name, text in shards.items() if 'worse that ever, with' in text],
            []
        )
        for name in ['part-257.txt', 'part-430.txt']:
            self.assertIn('worse than ever, with', shards[name], f'Missing in {name}')

        # 6. less that those of membrane proteins -> less than those of membrane proteins
        self.assertEqual(
            [name for name, text in shards.items() if 'are less that those of' in text],
            []
        )
        self.assertIn('are less than those of', shards['part-305.txt'])

        # 7. no more that a bargaining chip -> no more than a bargaining chip
        self.assertEqual(
            [name for name, text in shards.items() if 'no more that a' in text and 'bargaining' in text],
            []
        )
        for name in ['part-033.txt', 'part-345.txt']:
            self.assertIn('no more than a', shards[name], f'Missing in {name}')

        # 8. travelled more that 8,000 miles -> travelled more than 8,000 miles
        self.assertEqual(
            [name for name, text in shards.items() if 'more that 8,000' in text],
            []
        )
        for name in ['part-309.txt', 'part-520.txt']:
            self.assertIn('more than 8,000', shards[name], f'Missing in {name}')

        # 9. matters less that it did in the NixonAgnew era -> matters less than it did
        self.assertEqual(
            [name for name, text in shards.items() if 'matters less</span> that it did in the NixonAgnew era' in text],
            []
        )
        self.assertIn('matters less</span> than it did in the NixonAgnew era', shards['part-302.txt'])

        # 10. somebody to to the rescue -> somebody to come to the rescue
        self.assertEqual(
            [name for name, text in shards.items() if 'somebody to to the rescue' in text],
            []
        )
        self.assertIn('somebody to come to the rescue', shards['part-386.txt'])

        # 11. Go to Lutece in in expert drag -> Go to Lutece in expert drag
        self.assertEqual(
            [name for name, text in shards.items() if 'Go to Lutece in in expert drag' in text],
            []
        )
        for name in ['part-141.txt', 'part-326.txt']:
            self.assertIn('Go to Lutece in expert drag', shards[name], f'Missing in {name}')

        # 12. involved in in collision -> involved in a collision
        self.assertEqual(
            [name for name, text in shards.items() if 'involved in</span> in collision' in text],
            []
        )
        self.assertIn('involved in</span> a collision with an articulated lorry', shards['part-261.txt'])

        # 13. Duplicate the before The in bookfilm tag
        self.assertNotIn('the <span class="bookfilm">The Times</span>', shards['part-118.txt'])
        self.assertNotIn('for the <span class="bookfilm">The Daily Planet</span>', shards['part-269.txt'])
        self.assertNotIn('another name for the <span class="bookfilm">The Daily Mirror</span>', shards['part-311.txt'])

        # 14. Four seperate police forces -> Four separate police forces
        self.assertEqual(
            [name for name, text in shards.items() if 'Four seperate' in text],
            []
        )
        for name in ['part-107.txt', 'part-374.txt']:
            self.assertIn('Four separate', shards[name], f'Missing in {name}')

        # 15. incident occured -> incident occurred
        self.assertEqual(
            [name for name, text in shards.items() if 'incident occured when it was dark' in text],
            []
        )
        for name in ['part-230.txt', 'part-400.txt']:
            self.assertIn('incident occurred when it was dark', shards[name], f'Missing in {name}')

        # 16. damage occured yesterday -> damage occurred yesterday
        self.assertNotIn('damage occured yesterday', shards['part-256.txt'])
        self.assertIn('damage occurred yesterday', shards['part-256.txt'])

        # 17. Joint Liason Group -> Joint Liaison Group
        self.assertEqual(
            [name for name, text in shards.items() if 'Joint Liason Group' in text],
            []
        )
        for name in ['part-304.txt', 'part-533.txt']:
            self.assertIn('Joint Liaison Group', shards[name], f'Missing in {name}')

        # 18. liason committee -> liaison committee
        self.assertNotIn('with a liason committee', shards['part-315.txt'])
        self.assertIn('with a liaison committee', shards['part-315.txt'])

        # 19. independant -> independent
        self.assertEqual(
            [name for name, text in shards.items() if 'independant loci' in text or 'independant <span' in text],
            []
        )
        for name in ['part-079.txt', 'part-287.txt']:
            self.assertIn('independent', shards[name], f'Missing in {name}')
        for name in ['part-099.txt', 'part-392.txt']:
            self.assertIn('independent <span class="colloinexa">consultant psychiatrist</span>', shards[name], f'Missing in {name}')

        # 20. maintainance -> maintenance
        self.assertNotIn('maintainance', shards['part-003.txt'])
        self.assertIn('path building and maintenance', shards['part-003.txt'])

        # 21. miserable existance -> miserable existence
        self.assertNotIn('miserable existance', shards['part-382.txt'])
        self.assertIn('miserable existence', shards['part-382.txt'])

        # 22. embarassment -> embarrassment
        self.assertNotIn('embarassment of forgetting', shards['part-368.txt'])
        self.assertIn('embarrassment of forgetting', shards['part-368.txt'])

    def test_content_bug_fixes_20261123_batch3(self):
        """Regression test for infinitive tense, dropped auxiliaries, and comma spacing fixes."""
        entries_dir = Path("dictionary/entries")
        shards = {}
        for shard_path in sorted(entries_dir.glob("part-*.txt")):
            shards[shard_path.name] = shard_path.read_text(encoding="utf-8")

        lla_text = Path("dictionary/lla/extracted_lla.txt").read_text(encoding="utf-8")

        # 1. to suddenly became -> to suddenly become
        self.assertEqual(
            [name for name, text in shards.items() if 'to suddenly became very angry' in text],
            []
        )
        for name in ['part-015.txt', 'part-016.txt', 'part-168.txt', 'part-197.txt', 'part-262.txt', 'part-347.txt', 'part-400.txt', 'part-414.txt', 'part-502.txt']:
            self.assertIn('to suddenly become very angry', shards[name], f'Missing in {name}')
        self.assertNotIn('to suddenly became very angry', lla_text)
        self.assertIn('to suddenly become very angry', lla_text)

        # 2. to chose -> to choose
        self.assertEqual(
            [name for name, text in shards.items() if 'to chose' in text],
            []
        )
        self.assertIn('to choose its foreman', shards['part-137.txt'])
        self.assertIn('to choose between competing cosmological', shards['part-169.txt'])

        # 3. to held -> to hold
        self.assertEqual(
            [name for name, text in shards.items() if 'to held around twenty' in text],
            []
        )
        for name in ['part-128.txt', 'part-345.txt']:
            self.assertIn('to hold around twenty inmates', shards[name], f'Missing in {name}')

        # 4. to had -> to have
        self.assertEqual(
            [name for name, text in shards.items() if 'to had a monopoly' in text],
            []
        )
        for name in ['part-490.txt', 'part-505.txt']:
            self.assertIn('to have a monopoly', shards[name], f'Missing in {name}')

        # 5. Little more need to said -> Little more need be said
        self.assertNotIn('Little more need to said', shards['part-516.txt'])
        self.assertIn('Little more need be said', shards['part-516.txt'])

        # 6. savings have to made -> savings have to be made
        self.assertNotIn('savings have to made-but', shards['part-214.txt'])
        self.assertIn('savings have to be made-but', shards['part-214.txt'])

        # 7. information to held -> information to be held
        self.assertNotIn('information to held in the database', shards['part-030.txt'])
        self.assertIn('information to be held in the database', shards['part-030.txt'])

        # 8. Comma spacing fixes
        self.assertEqual(
            [name for name, text in shards.items() if 'plastic,such as' in text],
            []
        )
        for name in ['part-041.txt', 'part-284.txt', 'part-512.txt', 'part-513.txt']:
            self.assertIn('plastic, such as', shards[name], f'Missing in {name}')

        self.assertEqual(
            [name for name, text in shards.items() if 'enterprises,for example' in text],
            []
        )
        for name in ['part-069.txt', 'part-516.txt']:
            self.assertIn('enterprises, for example', shards[name], f'Missing in {name}')

        self.assertEqual(
            [name for name, text in shards.items() if 'smoothly,even when' in text],
            []
        )
        for name in ['part-129.txt', 'part-311.txt']:
            self.assertIn('smoothly, even when', shards[name], f'Missing in {name}')

        self.assertNotIn('Samuel Butler,published in 1872', shards['part-164.txt'])
        self.assertIn('Samuel Butler, published in 1872', shards['part-164.txt'])

        self.assertNotIn('Sunday trading,for example', shards['part-486.txt'])
        self.assertIn('Sunday trading, for example', shards['part-486.txt'])

    def test_content_bug_fixes_20261123_batch4(self):
        """Regression test for infinitive confusion, typos, dropped/transposed words, and a/an errors."""
        entries_dir = Path("dictionary/entries")
        shards = {}
        for shard_path in sorted(entries_dir.glob("part-*.txt")):
            shards[shard_path.name] = shard_path.read_text(encoding="utf-8")

        # 1. not to fed -> not to feel
        self.assertEqual(
            [name for name, text in shards.items() if 'not to fed the usual pang' in text],
            []
        )
        self.assertIn('not to feel the usual pang of nostalgia', shards['part-145.txt'])
        self.assertIn('not to feel the usual pang of nostalgia', shards['part-208.txt'])

        # 2. give rise Co -> give rise to
        self.assertNotIn('give rise Co', shards['part-383.txt'])
        self.assertIn('give rise to <span class="colloinexa">greater pressures</span>', shards['part-383.txt'])

        # 3. Add these to to pigeon -> to the pigeon
        self.assertNotIn('to to pigeon', shards['part-479.txt'])
        self.assertIn('Add these to the pigeon, with white wine', shards['part-479.txt'])

        # 4. allow hot a engine -> allow a hot engine
        self.assertNotIn('hot a engine', shards['part-230.txt'])
        self.assertNotIn('hot a engine', shards['part-447.txt'])
        self.assertIn('allow a hot engine and pipes to be covered immediately', shards['part-230.txt'])
        self.assertIn('allow a hot engine and pipes to be covered immediately', shards['part-447.txt'])

        # 5. A Ant nests -> Ant nests
        self.assertNotIn('<li>A Ant nests', shards['part-188.txt'])
        self.assertIn('<li>Ant nests are commonly found', shards['part-188.txt'])

        # 6. works for the<span class="bookfilm"> The Daily Planet</span> -> works for <span class="bookfilm">The Daily Planet</span>
        self.assertNotIn('works for the<span class="bookfilm"> The Daily Planet</span>', shards['part-274.txt'])
        self.assertIn('works for <span class="bookfilm">The Daily Planet</span>', shards['part-274.txt'])

        # 7. Lionel Weston is an former Englad scrum-half -> a former England
        self.assertNotIn('an former Englad', shards['part-240.txt'])
        self.assertIn('Lionel Weston is a former England scrum-half', shards['part-240.txt'])

        # 8. This is a easy but impressive dish -> an easy
        self.assertNotIn('<li>This is a easy but impressive', shards['part-162.txt'])
        self.assertIn('<li>This is an easy but impressive dish if you are <span class="nodeword">entertaining</span>', shards['part-162.txt'])

        # 9. if a event, activity, or story ends -> if an event
        self.assertEqual(
            [name for name, text in shards.items() if 'if a event, activity, or story ends' in text],
            []
        )
        self.assertIn('if an event, activity, or story ends', shards['part-160.txt'])
        self.assertIn('if an event, activity, or story ends', shards['part-171.txt'])

        # 10. A opportunity arose -> An opportunity arose
        self.assertNotIn('A opportunity arose from a primary study', shards['part-202.txt'])
        self.assertIn('An opportunity arose from a primary study', shards['part-202.txt'])
        self.assertNotIn('A <span class="colloinexa">opportunity arose</span>', shards['part-343.txt'])
        self.assertIn('An <span class="colloinexa">opportunity arose</span>', shards['part-343.txt'])

        # 11. Stevens had a unhappy childhood -> Stevens had an unhappy childhood
        self.assertEqual(
            [name for name, text in shards.items() if 'had a unhappy childhood' in text],
            []
        )
        self.assertIn('Stevens had an unhappy childhood in Manchester', shards['part-077.txt'])
        self.assertIn('Stevens had an unhappy childhood in Manchester', shards['part-530.txt'])

        # 12. a extreme measure -> an extreme measure
        self.assertNotIn('<span class="colloc collo">a extreme measure</span>', shards['part-172.txt'])
        self.assertNotIn('<span class="colloc collo">a extreme measure</span>', shards['part-303.txt'])
        self.assertIn('<span class="colloc collo">an extreme measure</span>', shards['part-172.txt'])
        self.assertIn('<span class="colloc collo">an extreme measure</span>', shards['part-303.txt'])

        # 13. limitations as a actor -> limitations as an actor
        self.assertEqual(
            [name for name, text in shards.items() if 'limitations as a actor' in text],
            []
        )
        for name in ['part-171.txt', 'part-283.txt', 'part-417.txt', 'part-450.txt']:
            self.assertIn('limitations as an actor', shards[name], f'Missing in {name}')

        # 14. centres on a examination -> on an examination
        self.assertNotIn('centres on a examination', shards['part-380.txt'])
        self.assertNotIn('centres on a examination', shards['part-484.txt'])
        self.assertIn('centres on an examination of how crime', shards['part-380.txt'])
        self.assertIn('centres on an examination of how crime', shards['part-484.txt'])

        # 15. by which a individual -> by which an individual
        self.assertNotIn('by which a individual', shards['part-375.txt'])
        self.assertIn('by which an individual <span class="colloinexa">becomes', shards['part-375.txt'])

        # 16. where a open-air -> where an open-air
        self.assertNotIn('where a open-air', shards['part-408.txt'])
        self.assertNotIn('where a open-air', shards['part-562.txt'])
        self.assertIn('where an open-air <span class="nodeword">reggae</span> festival', shards['part-408.txt'])
        self.assertIn('where an open-air reggae festival continued', shards['part-562.txt'])

        # 17. Public accountability is a essential component -> is an essential component
        self.assertEqual(
            [name for name, text in shards.items() if 'accountability is a <span class="colloinexa">essential' in text or 'accountability is a essential' in text],
            []
        )
        self.assertIn('accountability is an <span class="colloinexa">essential component</span>', shards['part-093.txt'])
        self.assertIn('accountability is an <span class="colloinexa">essential component</span>', shards['part-165.txt'])
        self.assertIn('accountability is an essential component', shards['part-495.txt'])

        # 18. a old tyre which is given -> an old tyre which is given
        self.assertNotIn('<span class="def">a old tyre which is given', shards['part-416.txt'])
        self.assertIn('<span class="def">an old tyre which is given a new rubber surface</span>', shards['part-416.txt'])

        # 19. a old-fashioned type of jacket -> an old-fashioned type of jacket
        self.assertNotIn('<span class="def">a old-fashioned type of <span class="nondv"><span class="refhwd">jacket', shards['part-331.txt'])
        self.assertIn('<span class="def">an old-fashioned type of <span class="nondv"><span class="refhwd">jacket', shards['part-331.txt'])

        # 20. at an slight angle -> at a slight angle
        self.assertNotIn('at an slight <span class="nodeword">angle</span>', shards['part-015.txt'])
        self.assertIn('at a slight <span class="nodeword">angle</span>', shards['part-015.txt'])

        # 21. An man in a neat gray suit -> A man in a neat gray suit
        self.assertNotIn('<li>An man in a <span class="nodeword">neat</span>', shards['part-326.txt'])
        self.assertIn('<li>A man in a <span class="nodeword">neat</span> gray suit sat on the other side of the bar.</li>', shards['part-326.txt'])

        # 22. An new investigation -> A new investigation
        self.assertNotIn('An new investigation led to Ferrier', shards['part-074.txt'])
        self.assertIn('A new investigation led to Ferrier\'s being', shards['part-074.txt'])

        # 23. an round grey stone -> a round grey stone
        self.assertEqual(
            [name for name, text in shards.items() if 'an round <span class="colloinexa">grey stone' in text or 'an round grey stone' in text],
            []
        )
        self.assertIn('a round <span class="colloinexa">grey stone</span>', shards['part-216.txt'])
        self.assertIn('a round <span class="colloinexa">grey stone</span>', shards['part-480.txt'])
        self.assertIn('a round grey stone, striped with white', shards['part-514.txt'])

        # 24. Strikes An national -> A national and indefinite strike (removed stray 'Strikes', fixed collocation)
        self.assertNotIn('Strikes An national', shards['part-249.txt'])
        self.assertNotIn('Strikes A national', shards['part-249.txt'])
        self.assertNotIn('Strikes</span> An national', shards['part-250.txt'])
        self.assertNotIn('Strikes</span> A national', shards['part-250.txt'])
        self.assertIn('A national and indefinite strike of bank workers began', shards['part-249.txt'])
        self.assertIn('A national and <span class="colloinexa">indefinite strike</span> of bank workers began', shards['part-250.txt'])

        # 25. An full inquest -> A full inquest
        self.assertNotIn('An full inquest will be held', shards['part-408.txt'])
        self.assertIn('A full inquest will be held later this year', shards['part-408.txt'])

        # 26. An black man -> A black man
        self.assertNotIn('An black man, his <span class="colloinexa">face streaming', shards['part-482.txt'])
        self.assertIn('A black man, his <span class="colloinexa">face streaming</span> with blood', shards['part-482.txt'])

        # 27. sleepless an night -> sleepless all night
        self.assertNotIn('sleepless an night', shards['part-509.txt'])
        self.assertIn('had kept her sleepless all night.', shards['part-509.txt'])

    def test_missed_duplicate_fixes_20261123(self):
        """Regression test for missed duplicates from commits 3ed2e92, c8ad511, and f5c0e0b."""
        entries_dir = Path("dictionary/entries")
        shards = {}
        for shard_path in sorted(entries_dir.glob("part-*.txt")):
            shards[shard_path.name] = shard_path.read_text(encoding="utf-8")

        # 1. Ramses II: in 13,000 BC -> in the 13th century BC
        self.assertNotIn("in 13,000 BC</li>", shards["part-426.txt"])
        self.assertIn("Ramses II, <span class=\"nodeword\">ruler</span> of Egypt in the 13th century BC</li>", shards["part-426.txt"])

        # 2. Trailing comma in example list items -> period
        self.assertNotIn("ambassador to Washington,</li>", shards["part-013.txt"])
        self.assertIn("Sir Auckland Geddes is the British <span class=\"nodeword\">ambassador</span> to Washington.</li>", shards["part-013.txt"])
        self.assertNotIn("reassuring voice,</li>", shards["part-123.txt"])
        self.assertIn("He has a <span class=\"nodeword\">deep</span>, reassuring voice.</li>", shards["part-123.txt"])
        self.assertNotIn("government interference,</li>", shards["part-195.txt"])
        self.assertIn("TV companies need the ability to operate <span class=\"nodeword\">freely</span>, with the minimum of government interference.</li>", shards["part-195.txt"])
        self.assertNotIn("mounting debts,</li>", shards["part-318.txt"])
        self.assertIn("He struggled on in the face of <span class=\"nodeword\">mounting</span> debts.</li>", shards["part-318.txt"])
        self.assertNotIn("new ideas,</li>", shards["part-557.txt"])
        self.assertIn("see if we can come up with some new ideas.</li>", shards["part-557.txt"])

        # 3. 12 -2 -> 12-2 and backtick
        for part_name in ["part-036.txt", "part-497.txt"]:
            self.assertNotIn("12 -2", shards[part_name])
            self.assertIn("'I hear you took a bit of a <span class=\"nodeword\">beating</span> last night.' 'Yeah, we lost 12-2.'</li>", shards[part_name])

        # 4. brightly- coloured -> brightly-coloured
        self.assertNotIn("brightly- <span class=\"nodeword\">coloured</span>", shards["part-088.txt"])
        self.assertIn("brightly-<span class=\"nodeword\">coloured</span>", shards["part-088.txt"])

        # 5. (=X ) -> (=X)
        item5_checks = [
            'be very amusing <span class="neutral">)</span>',
            'someone cannot be considered guilty until it is officially proved that they are guilty <span class="neutral">)</span>',
            'a child who is extremely good at doing something, for example playing music or speaking languages, from a very young age <span class="neutral">)</span>',
            'to explain something in a very short form <span class="neutral">)</span>',
            'say this when you do not know something or cannot do something <span class="neutral">)</span>',
            'taught to believe, think, or act in a particular way <span class="neutral">)</span>',
            'people who work in offices, banks etc, rather than in factories or with their hands <span class="neutral">)</span>',
            'used to say that half of the contents of a packet. bottle etc have been used <span class="neutral">)</span>',
            'racism that has happened for so long in a society or organization, that it has become accepted as normal <span class="neutral">)</span>',
            'money that someone has from property, investments etc rather than earning it by working <span class="neutral">)</span>',
            '(=ten <span class="nondv"><span class="refhwd">amendment</span><span class="suffix">s</span></span> )',
            '(=someone who plays the <span class="nondv"><span class="refhwd">cello</span></span> )',
            '(=ice cream served between two <span class="nondv"><span class="refhwd">biscuit</span><span class="suffix">s</span></span> )',
        ]
        for bad in item5_checks:
            self.assertEqual(
                [name for name, text in shards.items() if bad in text],
                [],
                f"Trailing space before closing paren still found: {bad}"
            )
        self.assertIn('be very amusing<span class="neutral">)</span>', shards['part-014.txt'])
        self.assertIn('(=ten <span class="nondv"><span class="refhwd">amendment</span><span class="suffix">s</span></span>)', shards['part-041.txt'])
        self.assertIn('(=someone who plays the <span class="nondv"><span class="refhwd">cello</span></span>)', shards['part-151.txt'])
        self.assertIn('(=ice cream served between two <span class="nondv"><span class="refhwd">biscuit</span><span class="suffix">s</span></span>)', shards['part-165.txt'])



if __name__ == '__main__':
    unittest.main()
