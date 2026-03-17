# Quickstart: Random Pokemon Game Setup Endpoint

## Prerequisites

- Python 3.12+
- `uv` installed

## Setup

```bash
uv sync
```

## Run Endpoint

```bash
uv run flask --app backend.app run --debug
```

## Verify Endpoint

```bash
curl http://localhost:5000/api/game/new
```

Expected successful shape:
- JSON object with `cards`
- `cards` length is 16
- each card includes `name` and `sprite_url`
- each Pokemon `name` appears exactly twice

## Run Tests

```bash
uv run pytest tests/unit/test_pokemon.py tests/contract/test_get_game_new.py
```

## Manual Validation

1. Call endpoint and verify 16 cards are returned.
2. Verify each Pokemon appears exactly twice.
3. Verify card order changes across repeated requests.
4. Simulate PokeAPI failure and verify non-success error response.
