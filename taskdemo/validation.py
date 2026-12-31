def validate(task):
    """Baseline only checks that a title is present."""
    return isinstance(task, dict) and bool(task.get("title"))
