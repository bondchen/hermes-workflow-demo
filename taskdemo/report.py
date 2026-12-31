"""taskdemo.report — combine the pending plan and a summary into one report."""

from taskdemo.pending import pending_by_priority
from taskdemo.summary import summarize


def priority_report(tasks, priority):
    """Return {"pending": pending tasks at `priority`, "summary": counts}."""
    tasks = list(tasks)  # one-pass iterables must feed both calls
    return {
        "pending": pending_by_priority(tasks, priority),
        "summary": summarize(tasks),
    }
