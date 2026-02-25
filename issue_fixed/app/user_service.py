import os
import re
import sqlite3
from contextlib import closing
from typing import Optional, Tuple

from app.config import DB_FILE

_USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_]{1,64}$")


def _ensure_db_initialized(db_file: str) -> None:
    """Ensure the users database exists with expected schema and seed data.

    This function is idempotent; safe to run on every call.
    """

    os.makedirs(os.path.dirname(db_file), exist_ok=True)
    with sqlite3.connect(db_file) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT NOT NULL
            )
            """
        )
        # Seed data if missing
        existing = conn.execute("SELECT COUNT(*) FROM users WHERE username = ?", ("alice",)).fetchone()[0]
        if existing == 0:
            conn.execute(
                "INSERT INTO users (username, email) VALUES (?, ?)",
                ("alice", "alice@example.com"),
            )
        conn.commit()


def _sanitize_username(username: str) -> Optional[str]:
    """Validate username against a safe pattern.

    Returns the trimmed username if valid, otherwise None.
    """

    if not isinstance(username, str):
        return None
    username = username.strip()
    if not username:
        return None
    if not _USERNAME_PATTERN.fullmatch(username):
        return None
    return username


def get_user_by_username(username: str) -> Optional[Tuple[int, str, str]]:
    """Fetch a user safely by username using parameterized queries.

    Returns a tuple (id, username, email) or None if not found/invalid.
    """

    sanitized = _sanitize_username(username)
    if sanitized is None:
        return None

    _ensure_db_initialized(DB_FILE)

    with closing(sqlite3.connect(DB_FILE)) as conn:
        conn.row_factory = sqlite3.Row
        with closing(conn.cursor()) as cursor:
            cursor.execute(
                "SELECT id, username, email FROM users WHERE username = ?",
                (sanitized,),
            )
            row = cursor.fetchone()
            if row is None:
                return None
            # Return as a tuple to remain compatible with existing tests
            return (row["id"], row["username"], row["email"])
