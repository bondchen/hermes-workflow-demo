"""taskdemo.plan — build a validated, priority-sorted plan."""

from taskdemo.priority import sort_tasks
from taskdemo.validation import validate


def plan(tasks):
    """Return a new list of the valid tasks sorted by ascending priority."""
    return sort_tasks([task for task in tasks if validate(task)])
