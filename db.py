import sqlite3
from datetime import datetime

from config import DB_PATH

def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cableway_checks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                status TEXT NOT NULL,
                motion_score REAL NOT NULL,
                reason TEXT NOT NULL,
                checked_at TEXT NOT NULL
            )
        """)
        conn.commit()


def save_check(status: str, motion_score: float, reason: str):
    init_db()

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO cableway_checks (
                status,
                motion_score,
                reason,
                checked_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                status,
                motion_score,
                reason,
                datetime.now().isoformat(),
            ),
        )
        conn.commit()


def latest_check():
    init_db()

    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        row = conn.execute("""
            SELECT *
            FROM cableway_checks
            ORDER BY id DESC
            LIMIT 1
        """).fetchone()

        if row is None:
            return None

        return dict(row)
