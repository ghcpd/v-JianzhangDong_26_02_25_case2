import os
import sqlite3
from contextlib import closing

DB_PATH = os.getenv("USERS_DB_PATH", "users.db")


def _ensure_schema(conn: sqlite3.Connection) -> None:
    """Create users table and seed minimal data if needed."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT NOT NULL
        )
        """
    )
    # Seed a default user for tests/demo.
    conn.execute(
        "INSERT OR IGNORE INTO users (username, email) VALUES (?, ?)",
        ("alice", "alice@example.com"),
    )
    conn.commit()


def get_user_by_username(username: str):
    """Fetch a user by username using a parameterized query.

    Prevents SQL injection by never interpolating user input into SQL.
    """
    if not isinstance(username, str) or not username:
        return None

    with closing(sqlite3.connect(DB_PATH)) as conn:
        _ensure_schema(conn)
        with closing(conn.cursor()) as cursor:
            cursor.execute(
                "SELECT id, username, email FROM users WHERE username = ?",
                (username,),
            )
            return cursor.fetchone()
