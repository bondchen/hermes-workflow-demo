def sort_tasks(tasks):
    """Return a new list sorted by ascending numeric priority."""
    return sorted(tasks, key=lambda task: task.get("priority", 3))
