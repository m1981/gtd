"""Resolve local storage independently of the shell working directory."""

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def data_path() -> Path:
    directory = Path(os.environ.get("GTD_DATA_DIR", "data")).expanduser()
    if not directory.is_absolute():
        directory = PROJECT_ROOT / directory
    return directory / "gtd.json"
