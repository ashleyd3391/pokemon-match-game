from __future__ import annotations

import random
from typing import Any

import requests


POKEAPI_URL_TEMPLATE = "https://pokeapi.co/api/v2/pokemon/{pokemon_id}"
DEFAULT_TIMEOUT_SECONDS = 5
DEFAULT_MAX_POKEMON_ID = 1025


class PokemonFetchError(RuntimeError):
    """Raised when Pokemon data cannot be fetched or assembled safely."""


def fetch_pokemon_seed(pokemon_id: int, session: Any | None = None) -> dict[str, str]:
    """Fetch one Pokemon and return normalized seed data."""
    http = session or requests

    try:
        response = http.get(
            POKEAPI_URL_TEMPLATE.format(pokemon_id=pokemon_id),
            timeout=DEFAULT_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
    except requests.RequestException as exc:
        raise PokemonFetchError("Failed to fetch Pokemon data from PokeAPI") from exc

    data = response.json()
    name = data.get("name")
    sprite_url = (data.get("sprites") or {}).get("front_default")

    if not name or not sprite_url:
        raise PokemonFetchError("Pokemon payload missing required name/sprite data")

    return {"name": str(name), "sprite_url": str(sprite_url)}


def get_random_pokemon_seeds(
    count: int = 8,
    max_pokemon_id: int = DEFAULT_MAX_POKEMON_ID,
    max_attempts: int = 200,
    rng: random.Random | None = None,
    session: Any | None = None,
) -> list[dict[str, str]]:
    """Fetch unique Pokemon seeds with bounded retries."""
    if count < 1:
        raise PokemonFetchError("Seed count must be positive")

    randomizer = rng or random.Random()
    used_names: set[str] = set()
    seeds: list[dict[str, str]] = []
    attempts = 0

    while len(seeds) < count and attempts < max_attempts:
        attempts += 1
        pokemon_id = randomizer.randint(1, max_pokemon_id)

        try:
            seed = fetch_pokemon_seed(pokemon_id, session=session)
        except PokemonFetchError:
            continue

        if seed["name"] in used_names:
            continue

        used_names.add(seed["name"])
        seeds.append(seed)

    if len(seeds) != count:
        raise PokemonFetchError("Unable to assemble enough valid Pokemon seeds")

    return seeds


def build_shuffled_cards(
    seed_count: int = 8,
    rng: random.Random | None = None,
    session: Any | None = None,
) -> list[dict[str, str]]:
    """Build 2x paired cards from unique seeds and shuffle the list."""
    randomizer = rng or random.Random()
    seeds = get_random_pokemon_seeds(count=seed_count, rng=randomizer, session=session)

    cards: list[dict[str, str]] = []
    for seed in seeds:
        card = {"name": seed["name"], "sprite_url": seed["sprite_url"]}
        cards.append(card)
        cards.append(card.copy())

    randomizer.shuffle(cards)
    return cards
