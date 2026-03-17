from pathlib import Path

from flask import Flask

from backend.api.game import game_blueprint
from backend.api.index import index_blueprint
from backend.api.scores import scores_blueprint
from backend.services.leaderboard import init_leaderboard_table


def create_app(testing: bool = False, leaderboard_db_path: str | None = None) -> Flask:
    app = Flask(__name__)
    app.config["TESTING"] = testing
    default_db_path = Path(__file__).resolve().parent / "leaderboard.db"
    app.config["LEADERBOARD_DB_PATH"] = leaderboard_db_path or str(default_db_path)

    init_leaderboard_table(app.config["LEADERBOARD_DB_PATH"])

    app.register_blueprint(index_blueprint)
    app.register_blueprint(game_blueprint)
    app.register_blueprint(scores_blueprint)
    return app


app = create_app()
