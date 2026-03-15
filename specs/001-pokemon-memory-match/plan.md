# Implementation Plan: Pokemon Memory Match

**Branch**: `001-pokemon-memory-match` | **Date**: 2026-03-15 | **Spec**: `specs/001-pokemon-memory-match/spec.md`
**Input**: Feature specification from `/specs/001-pokemon-memory-match/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

Build a browser-based Pokemon Memory Match game with a Flask backend that serves
a single-file HTML/CSS/JS frontend and REST API endpoints. Each game session
fetches random Pokemon sprites from PokeAPI, tracks moves and elapsed time, and
saves completed scores to a SQLite leaderboard ranked by computed score.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.12  
**Dependency Management**: `uv` (required)  
**Primary Dependencies**: Flask, pytest, requests  
**Storage**: SQLite (required)  
**Testing**: pytest (required)  
**Target Platform**: Local development in modern desktop browsers; deployable on Linux
**Project Type**: Web application (Flask backend + single-file frontend)  
**Performance Goals**: Initial game setup under 3 seconds in normal network conditions; API requests under 300ms p95 excluding external API latency  
**Constraints**: Minimal dependencies; no authentication; frontend limited to one HTML file with embedded CSS/JS; external Pokemon data must come from PokeAPI  
**Scale/Scope**: Single-course project scope; leaderboard stores top results for lightweight usage (hundreds to low thousands of entries)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] Uses Python with `uv` for dependency and execution workflows.
- [x] Backend framework is Flask.
- [x] Frontend is a single HTML file with embedded CSS/JS served by Flask.
- [x] Persistence uses SQLite.
- [x] Pokemon data source is `https://pokeapi.co` (PokéAPI).
- [x] Each planned feature has corresponding pytest coverage.
- [x] Authentication is out of scope and not introduced.

## Project Structure

### Documentation (this feature)

```text
specs/001-pokemon-memory-match/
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
├── app.py
├── api/
│   ├── game.py
│   └── leaderboard.py
├── services/
│   ├── pokeapi_client.py
│   ├── game_service.py
│   ├── score_service.py
│   └── leaderboard_service.py
├── models/
│   ├── db.py
│   └── leaderboard.py
├── templates/
│   └── index.html
└── static/
  └── (optional assets only if absolutely needed)

tests/
├── unit/
│   ├── test_score_service.py
│   ├── test_game_service.py
│   └── test_pokeapi_client.py
├── integration/
│   ├── test_game_flow.py
│   └── test_leaderboard_flow.py
└── contract/
  ├── test_get_new_game.py
  ├── test_post_leaderboard.py
  └── test_get_leaderboard.py

specs/
└── 001-pokemon-memory-match/
  ├── spec.md
  ├── plan.md
  ├── research.md
  ├── data-model.md
  ├── quickstart.md
  └── contracts/
    └── openapi.yaml
```

**Structure Decision**: Use a web-application structure with a Flask backend
and one HTML file in `backend/templates/index.html` that includes all CSS/JS.
Tests are split into unit, integration, and contract groups to enforce feature
coverage and REST API behavior.

## Complexity Tracking

No constitution violations identified.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
