"""Behavior tests for taskdemo.titles.sorted_titles."""

import unittest

from taskdemo.titles import sorted_titles


class SortedTitles(unittest.TestCase):
    def test_returns_titles_in_priority_order(self):
        low = {"title": "low", "priority": 3}
        high = {"title": "high", "priority": 1}
        mid = {"title": "mid", "priority": 2}
        self.assertEqual(sorted_titles([low, high, mid]), ["high", "mid", "low"])

    def test_skips_blank_non_string_and_malformed(self):
        good = {"title": "keep", "priority": 1}
        tasks = [
            None,
            "write docs",
            {"title": "", "priority": 1},
            {"title": "   ", "priority": 2},
            {"title": 42, "priority": 2},
            {"title": None, "priority": 2},
            {"priority": 2},
            good,
        ]
        self.assertEqual(sorted_titles(tasks), ["keep"])

    def test_preserves_duplicates_and_original_title(self):
        a = {"title": " same ", "priority": 2}
        b = {"title": " same ", "priority": 2}
        self.assertEqual(sorted_titles([a, b]), [" same ", " same "])

    def test_accepts_one_pass_iterable_without_mutating_input(self):
        a = {"title": "a", "priority": 3}
        b = {"title": "b", "priority": 1}
        original = [a, b]
        self.assertEqual(
            sorted_titles(item for item in [a, None, b]), ["b", "a"]
        )
        self.assertEqual(original, [a, b])

    def test_empty_input(self):
        self.assertEqual(sorted_titles([]), [])


if __name__ == "__main__":
    unittest.main()
