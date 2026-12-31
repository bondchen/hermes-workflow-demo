"""Behavior tests for taskdemo.pending.pending_by_priority."""

import unittest

from taskdemo.pending import pending_by_priority


class PendingByPriority(unittest.TestCase):
    def test_returns_valid_pending_tasks_with_requested_priority(self):
        wanted = {"title": "wanted", "priority": 2}
        tasks = [
            {"title": "other priority", "priority": 1},
            wanted,
            {"title": "done", "priority": 2, "done": True},
            None,
            {"title": "", "priority": 2},
            {"title": "bad priority", "priority": 9},
        ]
        self.assertEqual(pending_by_priority(tasks, 2), [wanted])

    def test_stable_order(self):
        first = {"title": "first", "priority": 3, "done": False}
        second = {"title": "second", "priority": 3}
        self.assertEqual(pending_by_priority([second, first], 3), [second, first])

    def test_only_done_is_true_is_completed(self):
        not_done = {"title": "false", "priority": 1, "done": False}
        no_flag = {"title": "missing", "priority": 1}
        none_done = {"title": "none", "priority": 1, "done": None}
        truthy_done = {"title": "truthy", "priority": 1, "done": "yes"}
        tasks = [not_done, no_flag, none_done, truthy_done,
                 {"title": "done", "priority": 1, "done": True}]
        self.assertEqual(pending_by_priority(tasks, 1), [not_done, no_flag, none_done, truthy_done])

    def test_rejects_invalid_priority_with_value_error(self):
        tasks = [{"title": "a", "priority": 1}]
        for bad in (True, False, 0, 4, -1, "2", 1.0, None):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    pending_by_priority(tasks, bad)

    def test_input_not_mutated(self):
        a = {"title": "a", "priority": 2}
        original = [a, None, {"title": "done", "priority": 2, "done": True}]
        pending_by_priority(original, 2)
        self.assertEqual(original, [a, None, {"title": "done", "priority": 2, "done": True}])


if __name__ == "__main__":
    unittest.main()
