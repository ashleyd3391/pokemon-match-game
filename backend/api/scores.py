from flask import Blueprint, current_app, jsonify, request

from backend.services.leaderboard import LeaderboardError, get_top_scores, insert_score


scores_blueprint = Blueprint("scores", __name__, url_prefix="/api")


def _validate_payload(payload: dict) -> str | None:
    required_fields = ("player_name", "move_count", "time_seconds")
    missing = [field for field in required_fields if field not in payload]
    if missing:
        return f"Missing required fields: {', '.join(missing)}"

    player_name = payload["player_name"]
    move_count = payload["move_count"]
    time_seconds = payload["time_seconds"]

    if not isinstance(player_name, str):
        return "player_name must be a string."

    trimmed_name = player_name.strip()
    if not trimmed_name:
        return "player_name must not be empty."
    if len(trimmed_name) > 40:
        return "player_name must be 40 characters or fewer."

    if not isinstance(move_count, int) or isinstance(move_count, bool) or move_count <= 0:
        return "move_count must be an integer greater than 0."

    if not isinstance(time_seconds, int) or isinstance(time_seconds, bool) or time_seconds < 0:
        return "time_seconds must be a non-negative integer."

    return None


@scores_blueprint.post("/scores")
def post_score() -> tuple:
    if not request.is_json:
        return jsonify({"error": "Request content type must be application/json."}), 400

    payload = request.get_json(silent=True)
    if payload is None or not isinstance(payload, dict):
        return jsonify({"error": "Request body must be valid JSON object."}), 400

    error_message = _validate_payload(payload)
    if error_message:
        return jsonify({"error": error_message}), 400

    try:
        score = insert_score(
            db_path=current_app.config["LEADERBOARD_DB_PATH"],
            name=payload["player_name"].strip(),
            moves=payload["move_count"],
            time_seconds=payload["time_seconds"],
        )
    except LeaderboardError:
        return jsonify({"error": "Failed to save score."}), 500

    return jsonify({"score": score}), 201


@scores_blueprint.get("/scores")
def get_scores() -> tuple:
    try:
        scores = get_top_scores(db_path=current_app.config["LEADERBOARD_DB_PATH"], limit=10)
    except LeaderboardError:
        return jsonify({"error": "Failed to load leaderboard scores."}), 500

    return jsonify({"scores": scores}), 200
