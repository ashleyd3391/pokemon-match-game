import sqlite3
from datetime import datetime, timezone
from typing import Any


class LeaderboardError(RuntimeError):
    pass


def _get_connection(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_leaderboard_table(db_path: str) -> None:
    query = """
    CREATE TABLE IF NOT EXISTS leaderboard (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        moves INTEGER NOT NULL,
        time_seconds INTEGER NOT NULL,
        created_at TEXT NOT NULL
    )
    """
    try:
        with _get_connection(db_path) as conn:
            conn.execute(query)
    except sqlite3.Error as exc:
        raise LeaderboardError("Failed to initialize leaderboard table.") from exc


def insert_score(db_path: str, name: str, moves: int, time_seconds: int) -> dict[str, Any]:
    created_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

    try:
        with _get_connection(db_path) as conn:
            cursor = conn.execute(
                """
                INSERT INTO leaderboard (name, moves, time_seconds, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (name, moves, time_seconds, created_at),
            )
            score_id = cursor.lastrowid
            row = conn.execute(
                """
                SELECT id, name, moves, time_seconds, created_at
                FROM leaderboard
                WHERE id = ?
                """,
                (score_id,),
            ).fetchone()
    except sqlite3.Error as exc:
        raise LeaderboardError("Failed to persist leaderboard score.") from exc

    if row is None:
        raise LeaderboardError("Failed to load saved leaderboard score.")

    return dict(row)
