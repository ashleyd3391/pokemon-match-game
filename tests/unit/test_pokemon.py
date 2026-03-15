import random

import pytest
import requests

from backend.services import pokemon
from backend.services.pokemon import PokemonFetchError


class _FakeResponse:
    def __init__(self, payload, status_code=200):
        self._payload = payload
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError("bad status")

    def json(self):
        return self._payload


class _FakeSession:
    def __init__(self, payload, status_code=200):
        self.payload = payload
        self.status_code = status_code

    def get(self, *_args, **_kwargs):
        return _FakeResponse(self.payload, self.status_code)


def test_fetch_pokemon_seed_success():
    payload = {"name": "pikachu", "sprites": {"front_default": "https://img/pika.png"}}
    seed = pokemon.fetch_pokemon_seed(25, session=_FakeSession(payload))
    assert seed == {"name": "pikachu", "sprite_url": "https://img/pika.png"}


def test_fetch_pokemon_seed_request_failure():
    class FailingSession:
        def get(self, *_args, **_kwargs):
            raise requests.RequestException("network")

    with pytest.raises(PokemonFetchError):
        pokemon.fetch_pokemon_seed(1, session=FailingSession())


def test_get_random_pokemon_seeds_returns_eight_unique(monkeypatch):
    names = [f"mon{i}" for i in range(1, 9)]
    call_count = {"i": 0}

    def fake_fetch(_pokemon_id, session=None):
        idx = call_count["i"]
        call_count["i"] += 1
        return {"name": names[idx], "sprite_url": f"https://img/{idx}.png"}

    monkeypatch.setattr(pokemon, "fetch_pokemon_seed", fake_fetch)
    seeds = pokemon.get_random_pokemon_seeds(count=8, rng=random.Random(7))

    assert len(seeds) == 8
    assert len({seed["name"] for seed in seeds}) == 8


def test_build_shuffled_cards_has_sixteen_and_pairs(monkeypatch):
    seeds = [{"name": f"mon{i}", "sprite_url": f"https://img/{i}.png"} for i in range(8)]

    monkeypatch.setattr(pokemon, "get_random_pokemon_seeds", lambda **_kwargs: seeds)
    cards = pokemon.build_shuffled_cards(seed_count=8, rng=random.Random(3))

    assert len(cards) == 16
    counts = {}
    for card in cards:
        counts[card["name"]] = counts.get(card["name"], 0) + 1
        assert "sprite_url" in card
    assert all(v == 2 for v in counts.values())


def test_missing_sprite_exhaustion_raises(monkeypatch):
    def bad_fetch(_pokemon_id, session=None):
        raise PokemonFetchError("Pokemon payload missing required name/sprite data")

    monkeypatch.setattr(pokemon, "fetch_pokemon_seed", bad_fetch)

    with pytest.raises(PokemonFetchError):
        pokemon.get_random_pokemon_seeds(count=8, max_attempts=10, rng=random.Random(2))


def test_shuffle_changes_order(monkeypatch):
    seeds = [{"name": f"mon{i}", "sprite_url": f"https://img/{i}.png"} for i in range(8)]
    monkeypatch.setattr(pokemon, "get_random_pokemon_seeds", lambda **_kwargs: seeds)

    unshuffled = []
    for seed in seeds:
        unshuffled.append({"name": seed["name"], "sprite_url": seed["sprite_url"]})
        unshuffled.append({"name": seed["name"], "sprite_url": seed["sprite_url"]})

    shuffled = pokemon.build_shuffled_cards(seed_count=8, rng=random.Random(11))
    assert shuffled != unshuffled
