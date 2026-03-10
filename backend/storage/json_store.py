import json
import os
import threading
from typing import Any, Dict, List, Optional

STORAGE_DIR = os.path.dirname(os.path.abspath(__file__))
_lock = threading.Lock()


def _get_file_path(filename: str) -> str:
    return os.path.join(STORAGE_DIR, filename)


def read_data(filename: str) -> List[Dict[str, Any]]:
    path = _get_file_path(filename)
    if not os.path.exists(path):
        return []
    with _lock:
        with open(path, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []


def write_data(filename: str, data: List[Dict[str, Any]]) -> None:
    path = _get_file_path(filename)
    with _lock:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


def append_data(filename: str, record: Dict[str, Any]) -> None:
    data = read_data(filename)
    data.append(record)
    write_data(filename, data)


def find_by_field(
    filename: str, field: str, value: Any
) -> List[Dict[str, Any]]:
    data = read_data(filename)
    return [item for item in data if item.get(field) == value]


def find_one(
    filename: str, field: str, value: Any
) -> Optional[Dict[str, Any]]:
    results = find_by_field(filename, field, value)
    return results[0] if results else None
