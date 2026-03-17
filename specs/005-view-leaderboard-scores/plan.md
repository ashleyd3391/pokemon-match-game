# Implementation Plan: View Leaderboard Scores

**Branch**: `004-view-leaderboard-scores` | **Date**: 2026-03-16 | **Spec**: `specs/005-view-leaderboard-scores/spec.md`
**Input**: Feature specification from `/specs/005-view-leaderboard-scores/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

Add a Flask endpoint `GET /api/scores` that reads from the SQLite `leaderboard`
table via Python's built-in `sqlite3`, returns the top 10 rows sorted by
`moves ASC` then `time_seconds ASC` (with deterministic final tie-break), and
maps each result to ranked JSON entries. Extend the existing single-file
frontend template to include a leaderboard screen displayed after the win
screen. The leaderboard view fetches `GET /api/scores`, renders a styled table,
and supports empty and error states. Add pytest tests for sorting logic, empty
state behavior, and endpoint response format.

## Technical Context

**Language/Version**: Python 3.12  
**Dependency Management**: `uv` (required)  
**Primary Dependencies**: Flask, pytest; Python stdlib `sqlite3`  
**Storage**: SQLite `leaderboard` table (`id`, `name`, `moves`, `time_seconds`, `created_at`)  
**Testing**: pytest (required)  
**Target Platform**: Local development on Windows/Linux; Flask dev server  
**Project Type**: Web application backend + frontend integration feature  
**Performance Goals**: `GET /api/scores` completes in <100 ms p95 for typical local datasets  
**Constraints**: Use built-in `sqlite3`; maintain single-file frontend (`backend/templates/index.html`); no auth; preserve existing endpoint behavior  
**Scale/Scope**: One endpoint enhancement + leaderboard read service function + frontend leaderboard view + focused tests

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] Uses Python with `uv` for dependency and execution workflows.
- [x] Backend framework is Flask.
- [x] Frontend remains a single HTML file with embedded CSS/JS served by Flask.
- [x] Persistence uses SQLite.
- [x] Pokemon data source remains `https://pokeapi.co` for Pokemon flows.
- [x] Each planned feature has corresponding pytest coverage.
- [x] Authentication is out of scope and not introduced.

## Project Structure

### Documentation (this feature)

```text
specs/005-view-leaderboard-scores/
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
├── app.py                          # existing; scores blueprint already registered
├── api/
│   ├── game.py                     # existing (unchanged)
│   ├── index.py                    # existing (unchanged)
│   └── scores.py                   # extend with GET /api/scores
├── services/
│   ├── pokemon.py                  # existing (unchanged)
│   └── leaderboard.py              # extend with top-10 read/query function
└── templates/
    └── index.html                  # extend with leaderboard screen UI + JS

tests/
├── contract/
│   ├── test_get_game_new.py        # existing (unchanged)
│   ├── test_post_scores.py         # existing (unchanged)
│   └── test_get_scores.py          # new: GET /api/scores contract tests
├── unit/
│   ├── test_pokemon.py             # existing (unchanged)
│   ├── test_leaderboard.py         # extend with sorting/empty-state tests
│   └── test_index_leaderboard.py   # optional frontend-structure tests if needed
└── ui/
    └── test_index_route.py         # extend with leaderboard marker assertions

specs/
└── 005-view-leaderboard-scores/
    ├── spec.md
    ├── plan.md
    ├── research.md
    ├── data-model.md
    ├── quickstart.md
    └── contracts/
        └── openapi.yaml
```

**Structure Decision**: Reuse existing `backend/api/scores.py` and
`backend/services/leaderboard.py` by adding read/query behavior instead of
creating separate modules. This keeps score persistence and score retrieval in
one cohesive area while preserving clear service boundaries and testability.

## Complexity Tracking

No constitution violations identified.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|--------------------------------------|
