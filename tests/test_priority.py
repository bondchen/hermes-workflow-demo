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
        high = {"title": "b", "priority": 4}
        self.assertEqual(sort_tasks([high, no_priority]), [no_priority, high])

    def test_stable_for_equal_priorities(self):
        first = {"title": "a", "priority": 2}
        second = {"title": "b", "priority": 2}
        result = sort_tasks([first, second])
        self.assertIs(result[0], first)
        self.assertIs(result[1], second)

    def test_input_not_mutated(self):
        a = {"title": "a", "priority": 2}
        b = {"title": "b", "priority": 1}
        original = [a, b]
        sort_tasks(original)
        self.assertEqual(original, [a, b])
