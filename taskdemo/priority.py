def sort_tasks(tasks):
    """Return a new list sorted by ascending numeric priority.

    Accepts any iterable (including one-pass iterators) and ignores
    entries that are not dictionaries. Any priority other than the exact
    integers 1, 2 or 3 (including a missing one) is treated as 3.
    """

    def rank(task):
        priority = task.get("priority")
        # bool is a subclass of int, so an exact type check is required.
        if type(priority) is int and priority in (1, 2, 3):
            return priority
        return 3

    return sorted((task for task in tasks if isinstance(task, dict)), key=rank)
