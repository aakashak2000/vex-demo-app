"""Entry points the web layer calls."""
from . import store


def create_note(form: dict) -> str:
    store.add(form["title"], form.get("body", ""))
    return "created"


def upload_notes(request_body: bytes) -> str:
    from .importer import import_uploaded
    return f"imported {import_uploaded(request_body)} notes"
