from flask import Flask

from backend.api.game import game_blueprint


def create_app(testing: bool = False) -> Flask:
    app = Flask(__name__)
    app.config["TESTING"] = testing
    app.register_blueprint(game_blueprint)
    return app


app = create_app()
