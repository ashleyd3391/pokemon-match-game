from backend.services.leaderboard import LeaderboardError


def _valid_payload(name="Ash", moves=24, time_seconds=91):
    return {
        "player_name": name,
        "move_count": moves,
        "time_seconds": time_seconds,
    }


def test_post_scores_success_shape(client):
    response = client.post("/api/scores", json=_valid_payload())

    assert response.status_code == 201
    payload = response.get_json()
    assert "score" in payload
    assert set(payload["score"].keys()) == {"id", "name", "moves", "time_seconds", "created_at"}


def test_post_scores_success_field_mapping(client):
    response = client.post("/api/scores", json=_valid_payload(name="Misty", moves=19, time_seconds=75))
    saved = response.get_json()["score"]

    assert saved["name"] == "Misty"
    assert saved["moves"] == 19
    assert saved["time_seconds"] == 75


def test_post_scores_missing_required_fields_returns_400(client):
    response = client.post("/api/scores", json={"player_name": "Ash"})

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_post_scores_invalid_player_name_returns_400(client):
    response = client.post("/api/scores", json=_valid_payload(name="   "))

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_post_scores_invalid_move_count_returns_400(client):
    response = client.post("/api/scores", json=_valid_payload(moves=0))

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_post_scores_invalid_time_seconds_returns_400(client):
    response = client.post("/api/scores", json=_valid_payload(time_seconds=-1))

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_post_scores_invalid_json_returns_400(client):
    response = client.post(
        "/api/scores",
        data="{bad-json",
        headers={"Content-Type": "application/json"},
    )

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_post_scores_non_json_content_type_returns_400(client):
    response = client.post(
        "/api/scores",
        data="player_name=Ash&move_count=2&time_seconds=8",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_post_scores_insert_failure_returns_500(client, monkeypatch):
    def fail_insert(**_kwargs):
        raise LeaderboardError("db down")

    monkeypatch.setattr("backend.api.scores.insert_score", fail_insert)

    response = client.post("/api/scores", json=_valid_payload())

    assert response.status_code == 500
    assert response.get_json() == {"error": "Failed to save score."}


def test_post_scores_500_does_not_leak_exception_text(client, monkeypatch):
    def fail_insert(**_kwargs):
        raise LeaderboardError("sqlite I/O crash details")

    monkeypatch.setattr("backend.api.scores.insert_score", fail_insert)

    response = client.post("/api/scores", json=_valid_payload())
    body = response.get_json()

    assert response.status_code == 500
    assert "sqlite" not in body["error"].lower()
    assert "error" in body
