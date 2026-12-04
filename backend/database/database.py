"""SQLite connection factory with a configurable database location."""

import os
import sqlite3
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def database_path() -> Path:
    configured = os.getenv("SAMPRAPTIAI_DATABASE_PATH", "./samprapti_ai.db")
    path = Path(configured).expanduser()
    if not path.is_absolute():
        path = Path.cwd() / path
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(database_path(), timeout=10)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA journal_mode=WAL")
    return connection
