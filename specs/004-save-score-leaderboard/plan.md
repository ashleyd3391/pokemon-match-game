# Implementation Plan: Save Completed Game Score to Leaderboard

**Branch**: `004-save-score-leaderboard` | **Date**: 2026-03-16 | **Spec**: `specs/004-save-score-leaderboard/spec.md`
**Input**: Feature specification from `/specs/004-save-score-leaderboard/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

Implement a Flask endpoint `POST /api/scores` that accepts JSON score payloads,
validates `player_name`, `move_count`, and `time_seconds`, and inserts valid
rows into a SQLite `leaderboard` table using Python's built-in `sqlite3`
module. Keep all DB operations in a separate `backend/services/leaderboard.py`
module. Return `201` with saved score data on success, `400` for invalid input,
and `500` for safe server error responses on DB failures. Add pytest contract
and unit tests covering valid inserts, validation failures, and persistence
error handling.

## Technical Context

**Language/Version**: Python 3.12  
**Dependency Management**: `uv` (required)  
**Primary Dependencies**: Flask, pytest; Python stdlib `sqlite3` for persistence  
**Storage**: SQLite (required); table `leaderboard` with `id`, `name`, `moves`, `time_seconds`, `created_at`  
**Testing**: pytest (required)  
**Target Platform**: Local development on Windows/Linux; Flask dev server  
**Project Type**: Web application backend feature  
**Performance Goals**: `POST /api/scores` completes in <100 ms p95 on localhost excluding disk contention  
**Constraints**: Use built-in `sqlite3` only (no ORM); keep DB logic isolated in `leaderboard.py`; no auth; maintain existing API behavior  
**Scale/Scope**: One new endpoint + one service module + one lightweight SQLite schema init + focused tests

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] Uses Python with `uv` for dependency and execution workflows.
- [x] Backend framework is Flask.
- [x] Frontend remains a single HTML file with embedded CSS/JS served by Flask.
- [x] Persistence uses SQLite.
- [x] Pokemon data source remains `https://pokeapi.co` for Pokemon data flows.
- [x] Each planned feature has corresponding pytest coverage.
- [x] Authentication is out of scope and not introduced.

## Project Structure

### Documentation (this feature)

```text
specs/004-save-score-leaderboard/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
backend/
├── app.py                      # existing; register scores blueprint
├── api/
│   ├── game.py                 # existing (unchanged)
│   ├── index.py                # existing (unchanged)
│   └── scores.py               # new: POST /api/scores endpoint
└── services/
    ├── pokemon.py              # existing (unchanged)
    └── leaderboard.py          # new: sqlite3 schema/init + insert logic

tests/
├── contract/
│   ├── test_get_game_new.py    # existing (unchanged)
│   └── test_post_scores.py     # new: endpoint contract/validation/error tests
├── ui/
│   └── test_index_route.py     # existing (unchanged)
└── unit/
    ├── test_pokemon.py         # existing (unchanged)
    └── test_leaderboard.py     # new: sqlite service-level tests

specs/
└── 004-save-score-leaderboard/
    ├── spec.md
    ├── plan.md
    ├── research.md
    ├── data-model.md
    ├── quickstart.md
    └── contracts/
        └── openapi.yaml
```

**Structure Decision**: Keep HTTP input validation in `backend/api/scores.py`
for clear request/response semantics, and isolate all SQLite concerns in
`backend/services/leaderboard.py` to preserve a clean service boundary and
unit-testability.

## Complexity Tracking

No constitution violations identified.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|--------------------------------------|
