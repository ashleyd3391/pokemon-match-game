# Quickstart: Pokemon Memory Match

## Prerequisites

- Python 3.12+
- `uv` installed

## Setup

```bash
uv sync
```

## Run Application

```bash
uv run flask --app backend.app run --debug
```

Open `http://localhost:5000`.

## Run Tests

```bash
uv run pytest
```

## Manual Validation Scenarios

1. Start a new game and verify cards are face down.
2. Flip two matching cards and confirm they remain face up.
3. Flip two non-matching cards and confirm they flip back.
4. Complete a game, submit a valid name, and verify score appears on leaderboard.
5. Open leaderboard with no entries (fresh DB) and verify empty-state message.
6. Force PokeAPI failure (disconnect network or mock failure) and verify recoverable error message.

## API Checks

```bash
curl http://localhost:5000/api/game/new
curl http://localhost:5000/api/leaderboard
curl -X POST http://localhost:5000/api/leaderboard \
  -H "Content-Type: application/json" \
  -d '{"player_name":"Ash","moves":24,"elapsed_seconds":90}'
```
