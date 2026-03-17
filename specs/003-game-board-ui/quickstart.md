# Quickstart: Game Board UI Served by Flask

## Prerequisites

- Python 3.12+
- `uv` installed
- Feature 002 (`002-random-pokemon-endpoint`) implemented — `GET /api/game/new`
  must be working before the UI can load cards

## Setup

```bash
uv sync
```

No new dependencies are needed. This feature uses the existing Flask
installation.

## Run the App

```bash
uv run flask --app backend.app run --debug
```

## Open the Game

Navigate to [http://localhost:5000/](http://localhost:5000/) in a browser.

Expected behaviour on page load:
- The browser calls `GET /api/game/new` automatically.
- 16 face-down cards appear in a 4×4 grid.
- Move counter shows `Moves: 0`.
- Timer shows `Time: 0s`.

## Manual Gameplay Validation

1. Click any card — it flips to reveal a Pokemon sprite.
2. Click a second card:
   - If sprites match: both cards remain face-up (matched).
   - If sprites do not match: both flip back face-down after ~1 second.
3. Move counter increments by 1 after each pair attempt.
4. Timer starts counting seconds after the first card click.
5. After all 8 pairs are matched, the win overlay appears showing final move
   count and elapsed time.
6. Click "Play Again" — the board resets, move counter and timer return to
   zero, and a fresh set of cards is fetched.

## Error Scenario

If `GET /api/game/new` fails (e.g., PokeAPI is down), the page displays a
human-readable error message instead of a broken board.

## Run Tests

```bash
uv run pytest tests/ui/test_index_route.py
```

## Run Full Test Suite

```bash
uv run pytest
```

Expected: all tests pass (existing 10 from feature 002 plus new route tests
from this feature).
