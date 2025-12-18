import json
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(filename):
    """Load a JSON file from the data directory."""
    path = DATA_DIR / filename
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def index_by_key(items, key):
    """Index a list of dicts by a given key."""
    return {item[key]: item for item in items}
