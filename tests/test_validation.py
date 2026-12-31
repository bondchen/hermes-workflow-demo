"""Behavior tests for taskdemo.validation.validate."""

import unittest

from taskdemo.validation import validate


class TestValidate(unittest.TestCase):
    def test_valid_and_rejected_tasks(self):
        valid = [
            {"title": "write docs", "priority": 1},
            {"title": "write docs", "priority": 2},
            {"title": "write docs", "priority": 3},
        ]
        for task in valid:
            with self.subTest(task=task):
                self.assertTrue(validate(task))

        rejected = [
            # not a dict / malformed
            None,
            "write docs",
            42,
            ["write docs"],
            # title problems
            {"priority": 2},
            {"title": "", "priority": 2},
            {"title": "   ", "priority": 2},
            {"title": None, "priority": 2},
            {"title": 7, "priority": 2},
            {"title": True, "priority": 2},
            # priority problems
            {"title": "write docs"},
            {"title": "write docs", "priority": 0},
            {"title": "write docs", "priority": 4},
            {"title": "write docs", "priority": -1},
            {"title": "write docs", "priority": True},
            {"title": "write docs", "priority": False},
            {"title": "write docs", "priority": 1.0},
            {"title": "write docs", "priority": 2.5},
            {"title": "write docs", "priority": "2"},
            {"title": "write docs", "priority": None},
        ]
        for task in rejected:
            with self.subTest(task=task):
                self.assertFalse(validate(task))


if __name__ == "__main__":
    unittest.main()
