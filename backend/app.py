from flask import Flask

from backend.api.game import game_blueprint
from backend.api.index import index_blueprint


def create_app(testing: bool = False) -> Flask:
    app = Flask(__name__)
    app.config["TESTING"] = testing
    app.register_blueprint(index_blueprint)
    app.register_blueprint(game_blueprint)
    return app


app = create_app()
