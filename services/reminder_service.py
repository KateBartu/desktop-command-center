import json
from pathlib import Path


REMINDERS_FILE = Path(__file__).resolve().parent.parent / "data" / "reminders.json"


def get_reminders():
    """Return reminders from the local reminders JSON file."""
    with REMINDERS_FILE.open("r", encoding="utf-8") as reminders_file:
        reminders = json.load(reminders_file)

    return reminders


def save_reminders(reminders):
    """Save reminders to the local reminders JSON file."""
    with REMINDERS_FILE.open("w", encoding="utf-8") as reminders_file:
        json.dump(reminders, reminders_file, indent=4)


def add_reminder(text):
    """Add a reminder to the local reminders JSON file."""
    reminders = get_reminders()
    reminders.append(text)
    save_reminders(reminders)


def delete_reminder(index):
    """Delete a reminder by index from the local reminders JSON file."""
    reminders = get_reminders()

    if 0 <= index < len(reminders):
        reminders.pop(index)
        save_reminders(reminders)
