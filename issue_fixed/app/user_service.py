import sqlite3
import os

# make path configurable via environment for testing
DB_PATH = os.environ.get("USER_DB_PATH", "users.db")


def _initialize_db():
    """Create the users database with a default entry if it doesn't exist."""
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            """CREATE TABLE users (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   username TEXT UNIQUE,
                   email TEXT)"""
        )
        # insert a known user for tests
        cursor.execute(
            "INSERT INTO users (username, email) VALUES (?, ?)" ,
            ("alice", "alice@example.com"),
        )
        conn.commit()
        conn.close()


# initialize on import so tests can rely on the data existing
_initialize_db()


def get_user_by_username(username):
    if not isinstance(username, str):
        raise ValueError("username must be a string")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # parameterized query prevents SQL injection
    cursor.execute(
        "SELECT id, username, email FROM users WHERE username = ?", (username,)
    )
    result = cursor.fetchone()
    conn.close()
    return result
