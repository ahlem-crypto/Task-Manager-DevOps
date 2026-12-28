def delete_task(tasks, task_id):

    task = next(
        (item for item in tasks if item["id"] == task_id),
        None
    )

    if task is None:
        raise ValueError(f"Task {task_id} was not found.")

    tasks.remove(task)

    return task


def search_tasks(tasks, query):

    term = query.strip().casefold()

    if not term:
        raise ValueError("Search query cannot be empty.")

    return [
        task for task in tasks
        if term in task["title"].casefold()
        or term in task["description"].casefold()
    ]
