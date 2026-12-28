import pytest
from task_manager.storage import load_tasks, save_tasks


def test_load_missing_file_returns_empty_list(tmp_path):
    file_path = tmp_path / "tasks.json"

    assert load_tasks(file_path) == []


def test_save_and_load_tasks(tmp_path):
    file_path = tmp_path / "tasks.json"
    tasks = [{"id": 1, "title": "Study DevOps"}]

    save_tasks(tasks, file_path)

    assert load_tasks(file_path) == tasks


def test_invalid_json_list_raises_error(tmp_path):
    file_path = tmp_path / "tasks.json"
    save_tasks({"invalid": True}, file_path)

    with pytest.raises(ValueError):
        load_tasks(file_path)
