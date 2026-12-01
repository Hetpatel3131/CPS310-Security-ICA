"""Persistence helpers for event registrations."""

import json
from pathlib import Path

REGISTRATIONS_FILE = Path("registrations.json")


def load_registrations(path: Path = REGISTRATIONS_FILE) -> list[dict]:
    if not path.exists():
        return []

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_registration(
    registration: dict,
    path: Path = REGISTRATIONS_FILE,
) -> None:
    registrations = load_registrations(path)
    registrations.append(registration)

    with path.open("w", encoding="utf-8") as file:
        json.dump(registrations, file, indent=2)
