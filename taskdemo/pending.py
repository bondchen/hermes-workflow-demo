"""taskdemo.pending — pick the pending plan entries at one priority."""

from taskdemo.plan import plan


def pending_by_priority(tasks, priority):
    """Return the valid, not-done tasks whose priority is exactly `priority`.

    Not-done means `done` is not True: only a True flag marks completion.
    Order follows the plan's stable sort, so equal priorities keep input order.
    """
    # bool is a subclass of int; True/False are not valid ranks
    if isinstance(priority, bool) or not isinstance(priority, int):
        raise ValueError("priority must be an integer in 1..3")
    if priority not in (1, 2, 3):
        raise ValueError("priority must be an integer in 1..3")
    return [
        task for task in plan(tasks)
        if task.get("done") is not True and task["priority"] == priority
    ]
