from backend.services.pokemon import PokemonFetchError


def _make_cards(order_offset=0):
    cards = []
    for i in range(8):
        name = f"mon{i}"
        sprite_url = f"https://img/{i}.png"
        cards.append({"name": name, "sprite_url": sprite_url})
        cards.append({"name": name, "sprite_url": sprite_url})
    if order_offset:
        cards = cards[order_offset:] + cards[:order_offset]
    return cards


def test_get_game_new_success_shape(client, monkeypatch):
    monkeypatch.setattr("backend.api.game.build_shuffled_cards", lambda seed_count=8: _make_cards())

    response = client.get("/api/game/new")
    assert response.status_code == 200

    payload = response.get_json()
    assert "cards" in payload
    assert len(payload["cards"]) == 16
    assert set(payload["cards"][0].keys()) == {"name", "sprite_url"}


def test_get_game_new_card_count_and_pair_integrity(client, monkeypatch):
    monkeypatch.setattr("backend.api.game.build_shuffled_cards", lambda seed_count=8: _make_cards())

    response = client.get("/api/game/new")
    cards = response.get_json()["cards"]

    counts = {}
    for card in cards:
        counts[card["name"]] = counts.get(card["name"], 0) + 1
    assert len(cards) == 16
    assert len(counts) == 8
    assert all(count == 2 for count in counts.values())


def test_get_game_new_returns_502_schema(client, monkeypatch):
    def raise_error(seed_count=8):
        raise PokemonFetchError("Failed to fetch Pokemon data from PokeAPI")

    monkeypatch.setattr("backend.api.game.build_shuffled_cards", raise_error)

    response = client.get("/api/game/new")
    assert response.status_code == 502
    payload = response.get_json()
    assert "error" in payload


def test_get_game_new_consecutive_order_differs(client, monkeypatch):
    states = {"i": 0}

    def sequence(seed_count=8):
        states["i"] += 1
        if states["i"] == 1:
            return _make_cards(order_offset=0)
        return _make_cards(order_offset=1)

    monkeypatch.setattr("backend.api.game.build_shuffled_cards", sequence)

    first = client.get("/api/game/new").get_json()["cards"]
    second = client.get("/api/game/new").get_json()["cards"]

    assert first != second
