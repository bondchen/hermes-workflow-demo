def summarize(tasks):
    tasks = [task for task in tasks if isinstance(task, dict)]
    done = sum(1 for task in tasks if task.get("done") is True)
    return {"total": len(tasks), "done": done, "pending": len(tasks) - done}
