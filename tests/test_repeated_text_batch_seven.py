"""Reviewed repeated words and neighboring text in every affected copy."""
import re
import unittest
from tests.test_dictionary_content import bodies


class RepeatedTextBatchSevenTests(unittest.TestCase):
    CASES = (
        ('\n\xb7 Mastic asphalt can be laid over any deck but, in general, a concrete base is preferred.\n\xb7 But next morning I was shovelling away anew, soon to discover the concrete base of the original pool.\n',
         (('concrete', 1), ('concretely', 1))),
        ('\n a small area of land, especially in a town or city, which you can use for growing your own vegetables.The land is usually owned by the local council, who charge a very low rent: \n\xb7 We grew the tomatoes on our allotment.\n',
         (('agricultural', 1), ('agriculturalist', 1), ('agriculture', 1), ('allotment', 1), ('farm', 2), ('homestead', 1), ('market garden', 1), ('market gardener', 1), ('orchard', 1), ('plantation', 1), ('ranch', 1), ('smallholding', 1), ('spread', 1))),
        ('\n (=used by planes)\n\xb7 high-octane aviation fuel\n',
         (('aviation', 1), ('fuel', 1))),
        ('\naviation fuel (=used by planes)\n\xb7 high-octane aviation fuel\n',
         (('fuel', 1),)),
        ("\n\xb7 There's a slight chance of some sunshine in the west, but nothing spectacular.\n\xb7 No eighteenth-century peace plan had the slightest chance of being put into practice.\n",
         (('slight', 1),)),
        ('\n\xb7 They gave me the number of Lomond Books to ring, when he returns from holiday.\n\xb7 The two have returned from a disastrous holiday in Greecebut the worst is yet to come.\n',
         (('holiday', 1),)),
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
