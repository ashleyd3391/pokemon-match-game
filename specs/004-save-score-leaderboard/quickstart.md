# Quickstart: Save Completed Game Score to Leaderboard

## Prerequisites

- Python 3.12+
- `uv` installed

## Setup

```bash
uv sync
```

## Run the App

```bash
uv run flask --app backend.app run --debug
```

## Verify Endpoint: Successful Save

```bash
curl -X POST http://localhost:5000/api/scores \
  -H "Content-Type: application/json" \
  -d '{"player_name":"Ash","move_count":24,"time_seconds":91}'
```

Expected successful shape:
- HTTP `201`
- JSON object with `score`
- `score` includes: `id`, `name`, `moves`, `time_seconds`, `created_at`

## Verify Validation Error

```bash
curl -X POST http://localhost:5000/api/scores \
  -H "Content-Type: application/json" \
  -d '{"player_name":"","move_count":0,"time_seconds":-5}'
```

Expected:
- HTTP `400`
- JSON object with `error`

## Run Feature Tests

```bash
uv run pytest tests/unit/test_leaderboard.py tests/contract/test_post_scores.py
```

## Run Full Suite

```bash
uv run pytest
```
