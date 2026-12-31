def validate(task):
    """True only for a dict with a nonblank string title and int priority in 1..3."""
    if not isinstance(task, dict):
        return False
    title = task.get("title")
    if not isinstance(title, str) or not title.strip():
        return False
    priority = task.get("priority")
    # bool is a subclass of int; a True/False priority is not an integer rank
    if isinstance(priority, bool) or not isinstance(priority, int):
        return False
    return priority in (1, 2, 3)
