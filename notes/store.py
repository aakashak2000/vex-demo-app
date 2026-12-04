"""In-memory note storage."""
import json
import pathlib

_NOTES: dict[str, str] = {}


def add(title: str, body: str) -> None:
    _NOTES[title] = body


def export(path: str) -> None:
    pathlib.Path(path).write_text(json.dumps(_NOTES, indent=2))
