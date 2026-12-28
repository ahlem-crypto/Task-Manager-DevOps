
def update_task(tasks, task_id, title=None, description=None):

    task = next(
        (item for item in tasks if item["id"] == task_id),
        None
    )

    if task is None:
        raise ValueError(f"Task {task_id} was not found.")

    if title is not None:
        if not title.strip():
            raise ValueError("Task title cannot be empty.")
        task["title"] = title.strip()

    if description is not None:
        task["description"] = description.strip()

    return task


def complete_task(tasks, task_id):

    task = next(
        (item for item in tasks if item["id"] == task_id),
        None
    )

    if task is None:
        raise ValueError(f"Task {task_id} was not found.")

    if task["completed"]:
        raise ValueError("Task is already completed.")

    task["completed"] = True

    return task
