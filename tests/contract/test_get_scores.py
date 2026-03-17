from backend.services.leaderboard import LeaderboardError


def _post_score(client, name, moves, time_seconds):
    return client.post(
        "/api/scores",
        json={
            "player_name": name,
            "move_count": moves,
            "time_seconds": time_seconds,
        },
    )


def test_get_scores_success_shape(client):
    _post_score(client, "Ash", 20, 88)

    response = client.get("/api/scores")
    assert response.status_code == 200

    payload = response.get_json()
    assert "scores" in payload
    assert isinstance(payload["scores"], list)
    if payload["scores"]:
        assert set(payload["scores"][0].keys()) == {
            "rank",
            "name",
            "moves",
            "time_seconds",
            "created_at",
        }


def test_get_scores_ranks_are_sequential(client):
    _post_score(client, "Ash", 20, 88)
    _post_score(client, "Misty", 18, 95)
    _post_score(client, "Brock", 18, 90)

    scores = client.get("/api/scores").get_json()["scores"]

    assert [row["rank"] for row in scores] == list(range(1, len(scores) + 1))


def test_get_scores_sorted_by_moves_then_time(client):
    _post_score(client, "Ash", 20, 88)
    _post_score(client, "Gary", 20, 50)
    _post_score(client, "Misty", 18, 95)
    _post_score(client, "Brock", 18, 90)

    scores = client.get("/api/scores").get_json()["scores"]

    assert [row["name"] for row in scores[:4]] == ["Brock", "Misty", "Gary", "Ash"]


def test_get_scores_empty_table_returns_empty_list(client):
    response = client.get("/api/scores")

    assert response.status_code == 200
    assert response.get_json() == {"scores": []}


def test_get_scores_returns_500_on_read_failure(client, monkeypatch):
    def fail_get_top_scores(**_kwargs):
        raise LeaderboardError("db read failure")

    monkeypatch.setattr("backend.api.scores.get_top_scores", fail_get_top_scores)

    response = client.get("/api/scores")
    assert response.status_code == 500
    assert response.get_json() == {"error": "Failed to load leaderboard scores."}
