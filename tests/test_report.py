"""Behavior tests for taskdemo.report.priority_report."""

import unittest

from taskdemo.report import priority_report


class PriorityReport(unittest.TestCase):
    def test_returns_pending_and_full_summary(self):
        tasks = [
            {"title": "wanted", "priority": 2},
            {"title": "other priority", "priority": 1},
            {"title": "done", "priority": 2, "done": True},
            None,
            "note",
        ]
        report = priority_report(tasks, 2)
        self.assertEqual(report["pending"], [{"title": "wanted", "priority": 2}])
        self.assertEqual(report["summary"], {"total": 3, "done": 1, "pending": 2})

    def test_accepts_one_pass_iterable(self):
        tasks = (
            task
            for task in (
                {"title": "a", "priority": 1},
                {"title": "b", "priority": 1, "done": True},
                None,
            )
        )
        report = priority_report(tasks, 1)
        self.assertEqual(report["pending"], [{"title": "a", "priority": 1}])
        self.assertEqual(report["summary"], {"total": 2, "done": 1, "pending": 1})

    def test_propagates_invalid_priority_value_error(self):
        tasks = [{"title": "a", "priority": 1}]
        for bad in (True, False, 0, 4, -1, "2", 1.0, None):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    priority_report(tasks, bad)

    def test_input_not_mutated(self):
        a = {"title": "a", "priority": 2}
        original = [a, None, {"title": "done", "priority": 2, "done": True}]
        priority_report(original, 2)
        self.assertEqual(original, [a, None, {"title": "done", "priority": 2, "done": True}])


if __name__ == "__main__":
    unittest.main()
