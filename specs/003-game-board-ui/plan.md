# Implementation Plan: Game Board UI Served by Flask

**Branch**: `003-game-board-ui` | **Date**: 2026-03-15 | **Spec**: `specs/003-game-board-ui/spec.md`
**Input**: Feature specification from `/specs/003-game-board-ui/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

Add a `GET /` Flask route that returns a single HTML document with all CSS and
JavaScript embedded inline. The JavaScript fetches `GET /api/game/new` on page
load, renders 16 face-down card elements in a CSS grid, and drives all game
logic — card flipping, pair matching, move counter, elapsed-time timer, and a
win screen. No external static files, no build tool, no additional Python
dependencies beyond the existing Flask installation. Pytest tests assert the
route returns HTTP 200 and that expected HTML structural markers are present in
the response body.

## Technical Context

**Language/Version**: Python 3.12  
**Dependency Management**: `uv` (required)  
**Primary Dependencies**: Flask (existing), pytest (existing) — no new Python packages  
**Storage**: SQLite (required by project constitution; no server-side session data for this feature — game state lives in client JS only)  
**Testing**: pytest (required) — route-level tests only; in-browser JS behaviour is validated manually  
**Target Platform**: Local development on Windows/Linux; Flask dev server  
**Project Type**: Web application frontend feature served by Flask  
**Performance Goals**: `GET /` responds in under 100 ms on localhost (HTML is static, no DB or upstream call)  
**Constraints**: All CSS and JS MUST be inline in the HTML response; no React/Vue/Svelte; no separate static file serving for this feature; do not introduce new Python packages  
**Scale/Scope**: One Flask route + one HTML template/string + two pytest test functions

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] Uses Python with `uv` for dependency and execution workflows.
- [x] Backend framework is Flask.
- [x] Frontend is a single HTML file with embedded CSS/JS served by Flask.
- [x] Persistence uses SQLite.
- [x] Pokemon data source is `https://pokeapi.co` (PokéAPI) — accessed via the existing `/api/game/new` endpoint, not by the frontend directly.
- [x] Each planned feature has corresponding pytest coverage.
- [x] Authentication is out of scope and not introduced.

## Project Structure

### Documentation (this feature)

```text
specs/003-game-board-ui/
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
├── app.py               # existing — registers game_blueprint; add index_blueprint here
├── api/
│   ├── game.py          # existing — GET /api/game/new (unchanged)
│   └── index.py         # new — GET / route returning HTML
└── services/
    └── pokemon.py       # existing (unchanged)

backend/templates/
└── index.html           # new — single HTML file with embedded <style> and <script>

tests/
├── unit/
│   └── test_pokemon.py  # existing (unchanged)
├── contract/
│   └── test_get_game_new.py  # existing (unchanged)
└── ui/
    └── test_index_route.py   # new — pytest tests for GET /

specs/
└── 003-game-board-ui/
    ├── spec.md
    ├── plan.md
    ├── research.md
    ├── data-model.md
    ├── quickstart.md
    └── contracts/
        └── openapi.yaml
```

**Structure Decision**: Add an `index_blueprint` in a new `backend/api/index.py`
module and register it in `backend/app.py` alongside the existing
`game_blueprint`. The HTML lives in `backend/templates/index.html`, which Flask
renders with `render_template`. This keeps the route handler tiny and the HTML
authoring in a real file, while still satisfying the "single HTML file" rule
(one template, embedded CSS + JS, no external assets).

## Complexity Tracking

No constitution violations identified.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|--------------------------------------|
