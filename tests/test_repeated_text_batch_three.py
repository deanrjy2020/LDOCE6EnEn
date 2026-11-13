"""Reviewed repeated-word contexts and their neighboring source content."""
import re
import unittest
from tests.test_dictionary_content import bodies


class RepeatedTextBatchThreeTests(unittest.TestCase):
    CASES = (
        (" to be very careful about choosing only the very best of something, or only exactly what you like, usually with the result that people think you are too careful about it: be particular about: \n\xb7 He's very particular about the clothes he buys.be particular about what/where etc: ",
         (('choose', 1), ('choosy', 1), ('fussily', 1), ('fussiness', 1), ('fussy', 1), ('particular', 1), ('picky', 1), ('selective', 1), ('selectively', 1), ('selectivity', 1), ('shop', 1))),
        ('\xb7 My colleagues kept making comments about my lack of experience. Meaning 2\nadjectives',
         (('experience', 1),)),
        ('\xb7 My colleagues kept making comments about my lack of experience.COLLOCATIONS\u2013 Meaning 2\nadjectives',
         (('experience', 1),)),
        ('\xb7 My colleagues kept making comments about my lack of experience.\n\u25ba&nbsp;lack experience',
         (('lack', 2),)),
        ('\xb7 Most of us value human life, but some people think of animals as being equally important.\n\u25ba although',
         (('although', 1), ('but', 1), ('however', 1), ('nevertheless', 1), ('whereas', 1))),
        ('\xb7 Most of us value human life, but some people think of animals as being equally important.\nalthough conjunction',
         (('but', 1),)),
        (' to talk about a particular subject when there is a risk that you may offend, annoy, or upset someone: \n\xb7 A boss who puts his arm around an employee is on dangerous ground and could risk charges of harassment.',
         (('danger', 1), ('dangerous', 1), ('ground', 1), ('high-risk', 1), ('lay', 1), ('open', 1), ('risk', 2), ('run', 1), ('territory', 1))),
        ("something's origins lie in something\n (=something comes from a particular place or develops from a particular situation)\n\xb7 a grape whose origins lie in northern Italy",
         (('lie', 3), ('origin', 1))),
        ("something's origins lie in something (=something comes from a particular place or develops from a particular situation)\n\xb7 a grape whose origins lie in northern Italy",
         (('origin', 1),)),
        ('\xb7 A child can only see the world from his or her own perspective.\n\u25ba&nbsp;suffer from ... phobia',
         (('from', 1),)),
        ('\xb7 A child can only see the world from his or her own perspective.\n\u25ba&nbsp;give (somebody) a perspective',
         (('perspective', 1),)),
        ('\xb7 A child can only see the world from his or her own perspective.\ngive (somebody) a perspective',
         (('perspective', 1),)),
        ('\xb7 A child can only see the world from his or her own perspective.\n\u25ba&nbsp;get/see something in perspective',
         (('see', 2),)),
        ('\xb7 A child can only see the world from his or her own perspective.\n\u25ba&nbsp;from a practical point of view',
         (('view', 2),)),
        (' use this when you want to know exact details about which direction something is in, about which direction someone is travelling in etc: \n\xb7 Which direction do we take once we reach the top of the hill?',
         (('ask', 1), ('direction', 1), ('way', 1), ('which', 1))),
        ('\xb7 I knew the sound of the horn would carry for miles.\n\u25ba&nbsp;make/do/carry out etc spot checks',
         (('carry', 2),)),
        ('\xb7 I knew the sound of the horn would carry for miles.\n\u25ba&nbsp;a sound stops',
         (('sound', 1),)),
        ('\xb7 I knew the sound of the horn would carry for miles.\na sound stops',
         (('sound', 1),)),
        ('The action must take place against a backdrop of some description, even if it is a blank black curtain.\n\u25ba in any/either event',
         (('any', 2),)),
        ('\xb7 The action must take place against a backdrop of some description, even if it is a blank black curtain.\n\xb7 In San Jose a stage with black leather curtains waited; they were the only passengers.',
         (('curtain', 1),)),
        ('The action must take place against a backdrop of some description, even if it is a blank black curtain.\n',
         (('description', 1),)),
        ('The action must take place against a backdrop of some description, even if it is a blank black curtain.\n\u25ba every dog has its/his day',
         (('every', 1),)),
        ('The action must take place against a backdrop of some description, even if it is a blank black curtain.\n\u25ba take some doing',
         (('some', 3),)),
        ('\xb7 This covers 90 per cent of their respective exports and will be phased in over 10 years.\n\xb7 The additional contributions would be phased in over three years, for a total increase of. 5 percent.',
         (('phase', 2),)),
        ('\xb7 City: Property without solid foundations Bricks and mortar were once thought to be as good as money in the bank.\n\xb7 Such a person lived and, in a sense floated on the air, without a solid foundation.',
         (('solid', 1), ('solidly', 1), ('solidness', 1))),
        ("He walked free from court after it was revealed that a detective in the case was sleeping with his first wife.\nHeather Mallender's murderer walks free - that sort of thing.",
         (('free', 4), ('walk', 1))),
        (" if something, especially a problem, stems from something else, it develops because of it and is directly connected with it: stem from (doing) something: \n\xb7 Many of my patients' anxieties stem from experiences in their childhood.",
         (('arise', 1), ('because', 1), ('come', 1), ('consequent', 1), ('product', 1), ('result', 2), ('stem', 1))),
        ('This afternoon there was a preview from a few old favorites. word sets\n',
         (('preview', 1),)),
    )

    def test_corrected_contexts_and_neighbors_in_all_copies(self):
        cache = {}
        for expected, cases in self.CASES:
            for key, count in cases:
                with self.subTest(key=key, expected=expected):
                    if key not in cache:
                        cache[key] = [re.sub('<[^>]+>', '', body) for body in bodies(key)]
                    self.assertEqual(sum(body.count(expected) for body in cache[key]), count)


if __name__ == '__main__':
    unittest.main()
