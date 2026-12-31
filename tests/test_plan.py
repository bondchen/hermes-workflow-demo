"""Behavior tests for taskdemo.plan.plan."""

import unittest

from taskdemo.plan import plan


class Plan(unittest.TestCase):
    def test_filters_invalid_and_sorts_valid(self):
        valid_low = {"title": "low", "priority": 3}
        valid_high = {"title": "high", "priority": 1}
        invalid = [
            None,
            "write docs",
            {"title": "", "priority": 2},
            {"title": "no priority"},
            {"title": "out of range", "priority": 9},
            {"title": "float", "priority": 1.0},
        ]
        result = plan([valid_low] + invalid + [valid_high])
        self.assertEqual(result, [valid_high, valid_low])

    def test_input_not_mutated(self):
        a = {"title": "a", "priority": 2}
        original = [a, None, {"title": "bad"}]
        plan(original)
        self.assertEqual(original, [a, None, {"title": "bad"}])

    def test_empty_and_all_invalid(self):
        self.assertEqual(plan([]), [])
        self.assertEqual(plan([None, {"title": ""}]), [])


if __name__ == "__main__":
    unittest.main()
