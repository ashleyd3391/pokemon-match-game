# Research: Save Completed Game Score to Leaderboard

## Decision 1: SQLite Access Strategy — stdlib `sqlite3`

- **Decision**: Use Python's built-in `sqlite3` module directly for all score
  persistence operations.
- **Rationale**: This satisfies the explicit feature request and keeps
  dependencies minimal under constitution constraints.
- **Alternatives considered**:
  - SQLAlchemy ORM: rejected due to added dependency and unnecessary abstraction
    for a single-table feature.
  - External wrapper libraries: rejected for the same dependency and complexity
    reasons.

## Decision 2: DB Logic Isolation in `leaderboard.py`

- **Decision**: Put schema initialization and insert operations in
  `backend/services/leaderboard.py`.
- **Rationale**: Clear separation of concerns: route handles HTTP semantics,
  service handles persistence details.
- **Alternatives considered**:
  - Inline SQL inside `backend/api/scores.py`: rejected because route code would
    become harder to test and maintain.

## Decision 3: Table Schema and Column Mapping

- **Decision**: Create a table named `leaderboard` with columns:
  `id INTEGER PRIMARY KEY AUTOINCREMENT`,
  `name TEXT NOT NULL`,
  `moves INTEGER NOT NULL`,
  `time_seconds INTEGER NOT NULL`,
  `created_at TEXT NOT NULL`.
- **Rationale**: Matches user request exactly while keeping schema simple and
  queryable.
- **Alternatives considered**:
  - Epoch integer timestamps: rejected in favor of ISO 8601 text for readability.
  - Separate date/time columns: rejected as unnecessary complexity.

## Decision 4: Request Validation Policy

- **Decision**: Enforce strict validation before database access:
  - Content-Type must be JSON.
  - Required keys: `player_name`, `move_count`, `time_seconds`.
  - `player_name`: non-empty string after trim, max length 40.
  - `move_count`: integer > 0.
  - `time_seconds`: integer >= 0.
- **Rationale**: Prevents invalid rows and provides deterministic client errors.
- **Alternatives considered**:
  - Silent coercion (e.g., string to int): rejected due to ambiguous behavior
    and hidden client-side bugs.

## Decision 5: Success Response Contract

- **Decision**: Return HTTP `201` with payload:
  `{ "score": { "id", "name", "moves", "time_seconds", "created_at" } }`.
- **Rationale**: Echoes canonical stored data and confirms DB write success.
- **Alternatives considered**:
  - Returning only `{ "ok": true }`: rejected because caller needs persisted row
    values for immediate UI feedback.

## Decision 6: Error Response Contract

- **Decision**:
  - Validation errors -> HTTP `400` with `{ "error": "..." }`.
  - DB failures -> HTTP `500` with `{ "error": "Failed to save score." }`.
- **Rationale**: Keeps API contract predictable and avoids leaking internals.
- **Alternatives considered**:
  - Returning raw exception strings for 500 paths: rejected for security and
    stability reasons.

## Decision 7: Schema Initialization Timing

- **Decision**: Ensure `leaderboard` table existence via an idempotent
  `CREATE TABLE IF NOT EXISTS` helper called by app startup and/or before first
  write in the service.
- **Rationale**: Avoids runtime insert failures on fresh environments while
  keeping deployment simple.
- **Alternatives considered**:
  - Manual one-off SQL setup only: rejected because it creates brittle setup
    steps and test fragility.

## Decision 8: Test Strategy

- **Decision**: Add:
  - Unit tests for `leaderboard.py` insert/init behavior using temp SQLite file.
  - Contract tests for `POST /api/scores` covering success, validation, and
    simulated service/database failures.
- **Rationale**: Separates persistence correctness from HTTP contract behavior.
- **Alternatives considered**:
  - Endpoint tests only: rejected because DB service edge cases become harder to
    isolate.

## Decision 9: Test Isolation of Database Path

- **Decision**: Use a test-specific DB path via app config (for example,
  `LEADERBOARD_DB_PATH`) and temporary files in pytest fixtures.
- **Rationale**: Prevents tests from polluting developer/local databases and
  ensures deterministic test runs.
- **Alternatives considered**:
  - Shared fixed database file in repo: rejected due to data leakage between tests.
