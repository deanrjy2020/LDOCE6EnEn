"""Correct repeated words in shared grammar labels and definitions."""
import re
import unittest
from tests.test_dictionary_content import bodies


class RepeatedTextBatchFourTests(unittest.TestCase):
    CASES = (
        ('\xb7 Young people still need to learn how to commit to a job and have goals for themselves.commit to do something: \n\xb7 The organization needs volunteers who can commit to work four hours a week.',
         (('assure', 1), ('commit', 1), ('guarantee', 1), ('pledge', 1), ('promise', 2), ('swear', 1), ('swearing', 1), ('vow', 1), ('word', 1))),
        ("\xb7 Come on Sam - it's time you got down to some homework.get down to doing something: \n\xb7 When the summer comes, we must get down to painting the outside of the house.get down to business: ",
         (('begin', 1), ('cracking', 1), ('down', 1), ('embark', 1), ('embarkation', 1), ('get', 1), ('launch', 1), ('proceed', 1), ('set', 1), ('settle', 1), ('start', 2))),
        ("\xb7 After lunch the children settled down to finish their science projects.settle down to doing something: \n\xb7 It was two o'clock before I could finally settle down to writing the next chapter.",
         (('begin', 1), ('cracking', 1), ('down', 1), ('embark', 1), ('embarkation', 1), ('get', 1), ('launch', 1), ('proceed', 1), ('set', 1), ('settle', 1), ('start', 2))),
        ('\xb7 We used to look forward to the weekends because that was when we could spend some time together.look forward to doing something: \n\xb7 I look forward to meeting you next month.',
         (('breath', 1), ('expectant', 1), ('expectantly', 1), ('forward', 1), ('hold', 1), ('impatient', 1), ('impatiently', 1), ('look', 1), ('patient', 1), ('patiently', 1), ('wait', 2))),
        ('\xb7 "Do you think we should tell him?" "Well, we ought to really."ought to do something: \n\xb7 You ought to go to church more often.',
         (('better', 1), ('duty', 1), ('job', 1), ('ought to', 1), ('should', 1))),
        (' if someone or something falls or moves unsteadily under the weight of something, they do this because they are carrying something that is too heavy for them to support: \n\xb7 Paul staggered under the weight of two backpacks.',
         (('carry', 1), ('loaded', 1), ('overload', 1), ('weight', 1))),
        (' (=a set of tools or equipment that you use to repair something)\n\xb7 a bicycle repair kit',
         (('kit', 2), ('repair', 2))),
        ('\xb7 I only used to have one or two cigarettes, but then I got into the habit of it.get into the habit of doing something: \n\xb7 Try to get into the habit of planning your work at the beginning of the day.',
         (('begin', 1), ('habit', 1), ('start', 2), ('take', 1), ('turn', 1))),
        ('\xb7 We will meet the cost of any expenses you may incur when travelling to your interview.meet the cost of doing something: \n\xb7 A local firm has agreed to meet the cost of sending ten lucky prize-winners on a dream holiday.',
         (('bill', 1), ('cost', 1), ('cough', 1), ('foot', 1), ('fork', 1), ('meet', 1), ('pay', 2), ('stump', 1))),
        (' a long and almost continuous series of events, people, objects etc that follow closely after each other: stream of: \n\xb7 Guides take the non-stop stream of visitors around the castle.in an endless stream (=continuously, in large numbers): ',
         (('catalogue', 1), ('chain', 1), ('course', 1), ('sequence', 1), ('series', 1), ('stream', 1), ('string', 1), ('succession', 1))),
        (' a set of clothes that you wear when you play football, tennis etc: \n\xb7 I told the children to put on their gym kit and go outside.',
         (('clothes', 1), ('gear', 1), ('kit', 1), ('strip', 1))),
        (" to stop doing something that has been an unhealthy or harmful habit: \n\xb7 If you've smoked for a long time it can be very difficult to quit.quit doing something: ",
         (('break', 1), ('come', 1), ('give', 1), ('grow', 1), ('habit', 1), ('kick', 1), ('quit', 1), ('stop', 2))),
        (" (=a person or animal that eats meat)\n\xb7 I'm not a big meat eater, but I do like chicken.",
         (('eater', 2), ('meat', 1))),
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
