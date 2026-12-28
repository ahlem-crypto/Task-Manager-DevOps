import pytest

from task_manager.update_complete import (
    update_task,
    complete_task
)


def sample_tasks():

    return [
        {
            "id": 1,
            "title": "Old",
            "description": "Text",
            "completed": False
        }
    ]


def test_update_task_changes_title_and_description():

    tasks = sample_tasks()

    updated = update_task(
        tasks,
        1,
        title="New",
        description="Updated"
    )

    assert updated["title"] == "New"
    assert updated["description"] == "Updated"


def test_complete_task_marks_task_done():

    tasks = sample_tasks()

    result = complete_task(tasks, 1)

    assert result["completed"] is True


def test_update_missing_task_fails():

    with pytest.raises(ValueError):
        update_task([], 99, title="Missing")
