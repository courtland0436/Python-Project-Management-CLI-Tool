import json
from pathlib import Path


def load_json(file_path):
    """Load JSON data from a file. Return an empty list if file doesn't exist or is invalid."""
    path = Path(file_path)

    if not path.exists():
        return []

    try:
        with open(path, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_json(file_path, data):
    """Save Python data as JSON to a file."""
    path = Path(file_path)

    with open(path, "w") as file:
        json.dump(data, file, indent=4)
