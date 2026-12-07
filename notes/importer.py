"""Import notes from a YAML file that a user uploads through the web form."""
import yaml

from . import store


def import_uploaded(uploaded_bytes: bytes) -> int:
    data = yaml.full_load(uploaded_bytes)   # parses whatever the user uploaded
    for title, body in (data or {}).items():
        store.add(str(title), str(body))
    return len(data or {})
