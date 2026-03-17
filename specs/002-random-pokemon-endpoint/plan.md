# Implementation Plan: Random Pokemon Game Setup Endpoint

**Branch**: `002-random-pokemon-endpoint` | **Date**: 2026-03-15 | **Spec**: `specs/002-random-pokemon-endpoint/spec.md`
**Input**: Feature specification from `/specs/002-random-pokemon-endpoint/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

Implement a minimal Flask endpoint `GET /api/game/new` that fetches Pokemon
data from PokeAPI using the `requests` library, assembles 8 unique Pokemon,
creates card pairs, shuffles the card list, and returns each card with `name`
and `sprite_url`. Fetch logic is isolated in `backend/services/pokemon.py` and
covered by pytest unit tests, with endpoint behavior covered by API tests.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.12  
**Dependency Management**: `uv` (required)  
**Primary Dependencies**: Flask, requests, pytest  
**Storage**: SQLite (required by project constitution; not used by this feature scope)  
**Testing**: pytest (required)  
**Target Platform**: Local development on Windows/Linux; Flask dev server
**Project Type**: Web application endpoint feature  
**Performance Goals**: Return a valid response under 2 seconds in normal network conditions excluding upstream API delays  
**Constraints**: Keep dependencies minimal; place fetch logic in `pokemon.py`; only implement `GET /api/game/new` scope  
**Scale/Scope**: Single endpoint + service module + tests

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
specs/002-random-pokemon-endpoint/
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
│   └── game.py
└── services/
  └── pokemon.py

tests/
├── unit/
│   └── test_pokemon.py
└── contract/
  └── test_get_game_new.py

specs/
└── 002-random-pokemon-endpoint/
  ├── spec.md
  ├── plan.md
  ├── research.md
  ├── data-model.md
  ├── quickstart.md
  └── contracts/
    └── openapi.yaml
```

**Structure Decision**: Use a minimal Flask backend structure with one endpoint
module and one dedicated fetch module (`pokemon.py`) plus focused pytest tests
for service logic and endpoint behavior.

## Complexity Tracking

No constitution violations identified.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
