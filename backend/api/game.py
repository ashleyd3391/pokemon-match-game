from flask import Blueprint, jsonify

from backend.services.pokemon import PokemonFetchError, build_shuffled_cards


game_blueprint = Blueprint("game", __name__, url_prefix="/api/game")


@game_blueprint.get("/new")
def get_new_game() -> tuple:
    try:
        cards = build_shuffled_cards(seed_count=8)
    except PokemonFetchError as exc:
        return jsonify({"error": str(exc)}), 502

    return jsonify({"cards": cards}), 200
