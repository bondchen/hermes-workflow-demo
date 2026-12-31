import unittest

from taskdemo.summary import summarize


class SummarizeCounts(unittest.TestCase):
    def test_counts_done_and_pending(self):
        tasks = [
            {"title": "a", "done": True},
            {"title": "b", "done": False},
            {"title": "c"},
            {"title": "d", "done": "yes"},
        ]
        self.assertEqual(
            summarize(tasks), {"total": 4, "done": 1, "pending": 3}
        )


class SummarizeMalformedTasks(unittest.TestCase):
    def test_ignores_non_dictionaries_and_counts_empty_dicts(self):
        tasks = ["note", 42, None, {}, {"title": "a", "done": True}]
        self.assertEqual(summarize(tasks), {"total": 2, "done": 1, "pending": 1})
        self.assertEqual(tasks, ["note", 42, None, {}, {"title": "a", "done": True}])


if __name__ == "__main__":
    unittest.main()
