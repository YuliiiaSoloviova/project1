import pickle
from pathlib import Path
from typing import Any


APP_DIR = Path.home() / ".personal_assistant"
APP_DIR.mkdir(exist_ok=True)


def get_data_file(filename: str) -> Path:
    return APP_DIR / filename


def save_data(data: Any, filename: str) -> None:
    file_path = get_data_file(filename)
    with open(file_path, "wb") as file:
        pickle.dump(data, file)


def load_data(filename: str, default: Any) -> Any:
    file_path = get_data_file(filename)

    if not file_path.exists():
        return default

    with open(file_path, "rb") as file:
        return pickle.load(file)