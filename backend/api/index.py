from flask import Blueprint, render_template

index_blueprint = Blueprint("index", __name__)


@index_blueprint.get("/")
def game_board() -> str:
    return render_template("index.html")
