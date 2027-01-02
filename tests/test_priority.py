import unittest
from taskdemo.priority import sort_tasks


class SortTasks(unittest.TestCase):
    def test_sorts_by_ascending_priority(self):
        a = {"title": "a", "priority": 3}
        b = {"title": "b", "priority": 1}
        c = {"title": "c", "priority": 2}
        self.assertEqual(sort_tasks([a, b, c]), [b, c, a])

    def test_missing_priority_defaults_to_three(self):
        no_priority = {"title": "a"}
        four = {"title": "b", "priority": 4}
        self.assertEqual(sort_tasks([four, no_priority]), [four, no_priority])

        below = {"title": "c", "priority": 2}
        self.assertEqual(sort_tasks([no_priority, below]), [below, no_priority])

        tie = {"title": "d", "priority": 3}
        self.assertEqual(sort_tasks([no_priority, tie]), [no_priority, tie])

    def test_out_of_range_priorities_rank_as_three(self):
        zero = {"title": "z", "priority": 0}
        negative = {"title": "n", "priority": -1}
        four = {"title": "f", "priority": 4}
        large = {"title": "l", "priority": 100}
        first = {"title": "p1", "priority": 1}
        second = {"title": "p2", "priority": 2}
        self.assertEqual(
            sort_tasks([zero, first, negative, second, four, large]),
            [first, second, zero, negative, four, large],
        )

    def test_non_int_priority_types_rank_as_three(self):
        flag = {"title": "t", "priority": True}
        off = {"title": "o", "priority": False}
        text = {"title": "s", "priority": "2"}
        fraction = {"title": "f", "priority": 2.0}
        nothing = {"title": "n", "priority": None}
        first = {"title": "p1", "priority": 1}
        self.assertEqual(
            sort_tasks([flag, first, off, text, fraction, nothing]),
            [first, flag, off, text, fraction, nothing],
        )

    def test_stable_for_equal_priorities(self):
        first = {"title": "a", "priority": 2}
        second = {"title": "b", "priority": 2}
        result = sort_tasks([first, second])
        self.assertIs(result[0], first)
        self.assertIs(result[1], second)

    def test_ignores_non_dictionaries_in_one_pass_iterable(self):
        first = {"title": "p1", "priority": 1}
        fallback = {"title": "m", "priority": 3}
        tasks = (item for item in ["junk", 42, None, first, ["n"], fallback])
        self.assertEqual(sort_tasks(tasks), [first, fallback])

    def test_equal_rank_stability_with_malformed_values(self):
        missing = {"title": "a"}
        four = {"title": "b", "priority": 4}
        three = {"title": "c", "priority": 3}
        flag = {"title": "d", "priority": True}
        another = {"title": "e", "priority": 3}
        result = sort_tasks([missing, four, three, flag, another])
        self.assertEqual(result, [missing, four, three, flag, another])
        self.assertIs(result[0], missing)
        self.assertIs(result[1], four)
        self.assertIs(result[2], three)
        self.assertIs(result[3], flag)
        self.assertIs(result[4], another)

    def test_input_not_mutated(self):
        a = {"title": "a", "priority": 2}
        b = {"title": "b", "priority": 1}
        original = [a, b]
        sort_tasks(original)
        self.assertEqual(original, [a, b])
