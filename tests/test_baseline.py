import unittest
from taskdemo.priority import sort_tasks
from taskdemo.summary import summarize
from taskdemo.validation import validate
from taskdemo.plan import plan

class Baseline(unittest.TestCase):
    def test_basics(self):
        task = {"title": "write", "priority": 2}
        self.assertEqual(sort_tasks([task]), [task])
        self.assertTrue(validate(task))
        self.assertEqual(summarize([task])["total"], 1)
        self.assertEqual(plan([task]), [task])
