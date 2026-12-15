"""Local accounts with salted password hashes. Legacy databases are not imported."""
from contextlib import closing
from pathlib import Path
import hashlib
import hmac
import os
import secrets
import sqlite3
import sys

ITERATIONS = 600_000


def database_path():
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
    return base / "Retro-DARK" / "accounts.db"


def connect():
    path = database_path()
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    conn = sqlite3.connect(path)
    if os.name == "posix":
        path.chmod(0o600)
    conn.execute("""CREATE TABLE IF NOT EXISTS accounts (
        id INTEGER PRIMARY KEY, name TEXT NOT NULL, username TEXT NOT NULL UNIQUE,
        salt BLOB NOT NULL, password_hash BLOB NOT NULL, iterations INTEGER NOT NULL
    )""")
    return conn


def digest(password, salt, iterations):
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)


def create(name, username, password):
    salt = secrets.token_bytes(16)
    password_hash = digest(password, salt, ITERATIONS)
    try:
        with closing(connect()) as conn, conn:
            conn.execute(
                "INSERT INTO accounts (name, username, salt, password_hash, iterations) VALUES (?, ?, ?, ?, ?)",
                (name, username, salt, password_hash, ITERATIONS),
            )
    except sqlite3.IntegrityError as exc:
        raise ValueError("Username already exists.") from exc
    except (OSError, sqlite3.Error) as exc:
        raise ValueError("Could not save the local account.") from exc


def verify(username, password):
    try:
        with closing(connect()) as conn:
            row = conn.execute(
                "SELECT salt, password_hash, iterations FROM accounts WHERE username = ?", (username,)
            ).fetchone()
        return bool(row and hmac.compare_digest(digest(password, row[0], row[2]), row[1]))
    except (OSError, sqlite3.Error, ValueError):
        return False
