# imane belkhira
import pytest

from task_manager.add_list import add_task, list_tasks


def test_add_task_creates_pending_task():

    tasks = []

    task = add_task(
        tasks,
        "Study DevOps",
        "Review CI"
    )

    assert task["id"] == 1
    assert task["title"] == "Study DevOps"
    assert task["completed"] is False


def test_list_tasks_returns_all_tasks():

    tasks = [
        {
            "id": 1,
            "title": "Study",
            "description": "",
            "completed": False
        }
    ]

    assert list_tasks(tasks) == tasks


def test_add_task_rejects_empty_title():

    with pytest.raises(ValueError):
        add_task([], "   ")
