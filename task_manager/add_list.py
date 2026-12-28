# imane belkhira
def add_task(tasks, title, description=""):
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty.")

    task_id = max(
        (task["id"] for task in tasks),
        default=0
    ) + 1

    task = {
        "id": task_id,
        "title": title.strip(),
        "description": description.strip(),
        "completed": False
    }

    tasks.append(task)
    return task


def list_tasks(tasks):
    for task in tasks:
        print(
            f"ID: {task['id']} | "
            f"Title: {task['title']} | "
            f"Description: {task['description']} | "
            f"Completed: {task['completed']}"
        )

    return list(tasks)
