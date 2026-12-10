"""Read the app's own bundled settings file (shipped with the code, never user input)."""
import pathlib

import yaml

_PATH = pathlib.Path(__file__).with_name("settings.yaml")


def load() -> dict:
    return yaml.safe_load(_PATH.read_text())
