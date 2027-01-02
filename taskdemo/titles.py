"""taskdemo.titles — list task titles in priority order."""

from taskdemo.priority import sort_tasks


def sorted_titles(tasks):
    """Return nonblank string titles of dict tasks in sort_tasks order."""
    titles = []
    for task in sort_tasks(tasks):
        title = task.get("title")
        if isinstance(title, str) and title.strip():
            titles.append(title)
    return titles
