[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/JYq1m1AW)
# Final Project

Deadline for pushing your commits to GitHub: 11:30AM (CST) on 2026-03-18

The goal of this final project is for you to exercise the skills you have developed with using AI-code assistants during this course.

You are free to choose a project topic that will be enjoyable for you.
You should endeavor to make it somewhat challenging: neither too easy nor too ambitious.

A good strategy is to start *early* and work on a *manageable* feature.
Get one feature working and tested first.
Then add one feature at a time until you have a satisfactory project.
Incremental work.

A bad strategy is to start with only 4 days to go, use up all of your usage on other tasks, to start with a feature that is too hard, or to stop after just doing one feature.

Requirements:
- You *must* work with either Claude Code or GitHub Copilot to develop your project.
- You *must* use spec-kit to develop your project's specification, architecture, implementation, etc.
- You *must* use Python and uv.
- You *must* have tests in your project.
- Your program *must* be developed with at least 4 features (uses of =/speckit.specify= ... =/speckit.implement=).

## Running the App

```bash
uv sync
uv run flask --app backend.app run --debug
```

Open [http://localhost:5000/](http://localhost:5000/) in a browser to play.

## API Endpoints

- `GET /` — Serves the Pokemon Memory Match game board (single HTML page with embedded CSS + JS).
- `GET /api/game/new` — Returns a new shuffled card payload `{ "cards": [...] }`.
  Each card contains `name` and `sprite_url`. Successful responses contain 16 cards (8 Pokemon pairs).
- `POST /api/scores` — Saves a completed score to SQLite `leaderboard` using JSON fields
  `player_name`, `move_count`, and `time_seconds`, and returns the saved score.
- `GET /api/scores` — Returns the top 10 leaderboard scores sorted by best result
  (`moves` ascending, then `time_seconds` ascending) with ranked entries.

## Running Tests

```bash
uv run pytest
```
