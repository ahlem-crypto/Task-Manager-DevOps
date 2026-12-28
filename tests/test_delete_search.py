import pytest

from task_manager.delete_search import (
    delete_task,
    search_tasks
)


def sample_tasks():

    return [
        {
            "id": 1,
            "title": "Study Python",
            "description": "DevOps",
            "completed": False
        },
        {
            "id": 2,
            "title": "Buy milk",
            "description": "Shopping",
            "completed": False
        }
    ]


def test_delete_task_removes_it():

    tasks = sample_tasks()

    deleted = delete_task(tasks, 1)

    assert deleted["id"] == 1
    assert len(tasks) == 1


def test_search_finds_title_case_insensitively():

    results = search_tasks(sample_tasks(), "python")

    assert len(results) == 1


def test_search_rejects_empty_query():

    with pytest.raises(ValueError):
        search_tasks(sample_tasks(), " ")
