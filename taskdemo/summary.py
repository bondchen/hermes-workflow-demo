def summarize(tasks):
    tasks = list(tasks)
    done = sum(1 for task in tasks if task.get("done") is True)
    return {"total": len(tasks), "done": done, "pending": len(tasks) - done}
