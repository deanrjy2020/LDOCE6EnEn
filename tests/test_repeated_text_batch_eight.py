"""Reviewed repeated words and neighboring text in every affected copy."""
import re
import unittest
from tests.test_dictionary_content import bodies


class RepeatedTextBatchEightTests(unittest.TestCase):
    CASES = (
        ("\n\xb7 His car was involved in a collision with an articulated lorry.\n\xb7 I cut up articulated lorries, rashly overtake, and dash through traffic lights when they're more red than amber.\n",
         (('articulated', 1), ('lorry', 1))),
        ('\n\xb7 His car was involved in a collision with an articulated lorry.\n\u25ba&nbsp;kill\n',
         (('collision', 1),)),
        ("\nShe was doing the best she could, but her heart just wasn't in it.\n\u25ba do something out of the goodness of your heart\n",
         (('heart', 1),)),
        ('\n\xb7 The results are now being followed up with an intensive programme for new technical literature and an advertising campaign.\n\u25ba&nbsp;research\n',
         (('intensive', 1), ('intensively', 1))),
        ("\nShe was doing the best she could, but her heart just wasn't in it.\n\u25ba it does your heart good to see/hear something\n",
         (('it', 2),)),
        ('\n\xb7 According to figures from Thames Valley police crime in multi-storey car parks is on the increase.\n\xb7 The hotel has no private parking space but has arranged concessionary access to a municipal multi-storey car park nearby off Southgate Street.\n',
         (('multi-storey', 1),)),
        ('\n\xb7 At the same time they are using propaganda and terror to boost their position in the countryside.\n\xb7 A place where there are no foreign journalists, no chance to use him for propaganda.\n',
         (('propaganda', 1), ('propagandist', 1), ('propagandize', 1))),
        ('\n\xb7 Is it worth the trouble of allowing members to propose resolutions?\n\xb7 A proposed resolution to oppose voucher plans and charter schools provoked a spirited debate on the convention floor.\n',
         (('propose', 1), ('resolution', 1))),
        ("\nShe was doing the best she could, but her heart just wasn't in it.\n\u25ba I couldn't help myself/she couldn't help herself etc\n",
         (('t', 1),)),
    )

    def test_corrected_contexts_and_neighbors_in_all_copies(self):
        cache = {}
        for expected, cases in self.CASES:
            for key, count in cases:
                with self.subTest(key=key, expected=expected):
                    if key not in cache:
                        cache[key] = ['\n' + re.sub('<[^>]+>', '', body) + '\n' for body in bodies(key)]
                    self.assertEqual(sum(body.count(expected) for body in cache[key]), count)


if __name__ == '__main__':
    unittest.main()
