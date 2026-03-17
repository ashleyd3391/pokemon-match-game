import sqlite3

import pytest

from backend.services.leaderboard import LeaderboardError, init_leaderboard_table, insert_score


def test_init_leaderboard_table_creates_schema(tmp_path):
    db_path = tmp_path / "unit-leaderboard.db"
    init_leaderboard_table(str(db_path))

    with sqlite3.connect(db_path) as conn:
        row = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='leaderboard'"
        ).fetchone()

    assert row is not None


def test_insert_score_returns_saved_row(tmp_path):
    db_path = tmp_path / "unit-leaderboard.db"
    init_leaderboard_table(str(db_path))

    saved = insert_score(str(db_path), name="Brock", moves=14, time_seconds=52)

    assert saved["id"] >= 1
    assert saved["name"] == "Brock"
    assert saved["moves"] == 14
    assert saved["time_seconds"] == 52
    assert isinstance(saved["created_at"], str)
    assert saved["created_at"]


def test_insert_score_raises_leaderboard_error_on_sql_failure(tmp_path, monkeypatch):
    db_path = tmp_path / "unit-leaderboard.db"
    init_leaderboard_table(str(db_path))

    def fail_connect(_db_path):
        raise sqlite3.Error("disk full")

    monkeypatch.setattr("backend.services.leaderboard._get_connection", fail_connect)

    with pytest.raises(LeaderboardError):
        insert_score(str(db_path), name="Gary", moves=11, time_seconds=44)
