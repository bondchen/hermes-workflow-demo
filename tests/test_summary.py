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


if __name__ == "__main__":
    unittest.main()
