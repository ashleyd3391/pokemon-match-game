# Research: Pokemon Memory Match

## Decision 1: Backend And Routing Stack

- Decision: Use Flask with route modules for REST API endpoints and one route for the game UI.
- Rationale: Flask satisfies constitution requirements and keeps dependencies minimal.
- Alternatives considered:
  - FastAPI: rejected because backend must be Flask.
  - Multi-page server rendering: rejected because frontend must be one HTML file.

## Decision 2: Frontend Delivery Model

- Decision: Serve a single `index.html` file from Flask templates, with embedded CSS and JS.
- Rationale: Matches constitution and avoids frontend build tooling.
- Alternatives considered:
  - Separate JS/CSS files: rejected to keep to strict single-file frontend requirement.
  - SPA framework: rejected to keep dependencies minimal and architecture simple.

## Decision 3: Data Storage

- Decision: Use SQLite for leaderboard persistence via Python `sqlite3` module.
- Rationale: SQLite is required, lightweight, and available in Python standard library.
- Alternatives considered:
  - SQLAlchemy ORM: rejected to reduce dependencies for this project scope.
  - In-memory leaderboard only: rejected because scores must persist.

## Decision 4: Pokemon Data Retrieval

- Decision: Fetch random Pokemon records from PokeAPI and extract sprite URL from each record.
- Rationale: Guarantees every game can differ while using the required external source.
- Alternatives considered:
  - Local static Pokemon list: rejected because Pokemon must come from PokeAPI.
  - Downloading complete Pokemon catalog first: rejected as unnecessary upfront complexity.

## Decision 5: Score Calculation

- Decision: Compute score from moves and elapsed time using a deterministic formula where lower moves/time produce higher score.
- Rationale: Supports fairness, easy ranking, and direct testability.
- Alternatives considered:
  - Time-only scoring: rejected because moves are part of requirements.
  - Moves-only scoring: rejected because time is part of requirements.

## Decision 6: API Contract Shape

- Decision: Expose three REST endpoints:
  - `GET /api/game/new` for a randomized card set.
  - `POST /api/leaderboard` to save completed score.
  - `GET /api/leaderboard?limit=10` to fetch top scores.
- Rationale: Minimal API surface that covers all user stories.
- Alternatives considered:
  - Session-heavy stateful server game API: rejected to keep backend simple.
  - GraphQL: rejected due to unnecessary complexity and dependencies.

## Decision 7: Test Strategy

- Decision: Use `pytest` with three layers:
  - Unit tests for score/game/PokeAPI service logic.
  - Contract tests for REST response shapes and status codes.
  - Integration tests for end-to-end game and leaderboard behavior with SQLite test DB.
- Rationale: Meets constitution requirement that every feature has tests.
- Alternatives considered:
  - Unit tests only: rejected because API behavior would be under-validated.
  - Browser-only UI tests: rejected for unnecessary complexity in course scope.
