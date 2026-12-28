
import json
from pathlib import Path

DEFAULT_DATA_FILE = Path("tasks.json")


def load_tasks(data_file=DEFAULT_DATA_FILE):
    path = Path(data_file)

    if not path.exists():
        return []

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Task data must be a JSON list.")

    return data


def save_tasks(tasks, data_file=DEFAULT_DATA_FILE):
    path = Path(data_file)

    with path.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)
