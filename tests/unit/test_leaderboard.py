import sqlite3

import pytest

from backend.services.leaderboard import (
    LeaderboardError,
    get_top_scores,
    init_leaderboard_table,
    insert_score,
)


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


def test_get_top_scores_sorted_by_moves_then_time(tmp_path):
    db_path = tmp_path / "unit-leaderboard.db"
    init_leaderboard_table(str(db_path))

    insert_score(str(db_path), name="Ash", moves=20, time_seconds=88)
    insert_score(str(db_path), name="Gary", moves=20, time_seconds=50)
    insert_score(str(db_path), name="Misty", moves=18, time_seconds=95)
    insert_score(str(db_path), name="Brock", moves=18, time_seconds=90)

    scores = get_top_scores(str(db_path), limit=10)

    assert [row["name"] for row in scores[:4]] == ["Brock", "Misty", "Gary", "Ash"]
    assert [row["rank"] for row in scores] == list(range(1, len(scores) + 1))


def test_get_top_scores_respects_limit(tmp_path):
    db_path = tmp_path / "unit-leaderboard.db"
    init_leaderboard_table(str(db_path))

    for i in range(12):
        insert_score(str(db_path), name=f"P{i}", moves=30 - i, time_seconds=200 + i)

    scores = get_top_scores(str(db_path), limit=10)

    assert len(scores) == 10


def test_get_top_scores_empty_returns_empty_list(tmp_path):
    db_path = tmp_path / "unit-leaderboard.db"
    init_leaderboard_table(str(db_path))

    scores = get_top_scores(str(db_path), limit=10)

    assert scores == []


def test_get_top_scores_raises_leaderboard_error_on_sql_failure(tmp_path, monkeypatch):
    db_path = tmp_path / "unit-leaderboard.db"
    init_leaderboard_table(str(db_path))

    def fail_connect(_db_path):
        raise sqlite3.Error("read failure")

    monkeypatch.setattr("backend.services.leaderboard._get_connection", fail_connect)

    with pytest.raises(LeaderboardError):
        get_top_scores(str(db_path), limit=10)
