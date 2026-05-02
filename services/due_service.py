import json
from pathlib import Path


DUE_ITEMS_FILE = Path(__file__).resolve().parent.parent / "data" / "due_items.json"


def get_due_items():
    """Return due items from the local due items JSON file."""
    with DUE_ITEMS_FILE.open("r", encoding="utf-8") as due_items_file:
        due_items = json.load(due_items_file)

    return due_items
