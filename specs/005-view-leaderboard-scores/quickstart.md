# Quickstart: View Leaderboard Scores

## Prerequisites

- Python 3.12+
- `uv` installed
- Feature 004 score-saving implemented (`POST /api/scores`)

## Setup

```bash
uv sync
```

## Run the App

```bash
uv run flask --app backend.app run --debug
```

## Verify API: Seed Scores

Run a few sample inserts:

```bash
curl -X POST http://localhost:5000/api/scores -H "Content-Type: application/json" -d '{"player_name":"Ash","move_count":20,"time_seconds":80}'
curl -X POST http://localhost:5000/api/scores -H "Content-Type: application/json" -d '{"player_name":"Misty","move_count":18,"time_seconds":95}'
curl -X POST http://localhost:5000/api/scores -H "Content-Type: application/json" -d '{"player_name":"Brock","move_count":18,"time_seconds":90}'
```

## Verify API: Read Leaderboard

```bash
curl http://localhost:5000/api/scores
```

Expected behavior:
- HTTP `200`
- JSON object with `scores`
- max 10 entries
- ordered by `moves` ascending, then `time_seconds` ascending
- each score includes `rank`, `name`, `moves`, `time_seconds`, `created_at`

## Frontend Validation

1. Open `http://localhost:5000/`.
2. Complete a game to reach the win screen.
3. Click "View Leaderboard" on the win screen.
4. Confirm a styled leaderboard table appears with top 10 scores.
5. Confirm empty state message appears when no scores exist.
6. Confirm API error message appears if leaderboard fetch fails.

## Run Feature Tests

```bash
uv run pytest tests/unit/test_leaderboard.py tests/contract/test_get_scores.py tests/ui/test_index_route.py
```

## Run Full Suite

```bash
uv run pytest
```
