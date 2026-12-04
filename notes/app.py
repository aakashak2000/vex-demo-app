"""Entry points the web layer calls."""
from . import store


def create_note(form: dict) -> str:
    store.add(form["title"], form.get("body", ""))
    return "created"
