# Research: View Leaderboard Scores

## Decision 1: Endpoint Surface for Reading Scores

- **Decision**: Extend `backend/api/scores.py` to support `GET /api/scores`
  alongside existing `POST /api/scores`.
- **Rationale**: Keeps all leaderboard-related HTTP routes in one blueprint and
  minimizes file sprawl.
- **Alternatives considered**:
  - Separate read-only blueprint/module: rejected because it fragments one
    cohesive feature area without adding clear value.

## Decision 2: Query Strategy in sqlite3

- **Decision**: Implement a service function in
  `backend/services/leaderboard.py` that executes:
  `SELECT name, moves, time_seconds, created_at FROM leaderboard ORDER BY moves ASC, time_seconds ASC, id ASC LIMIT 10`.
- **Rationale**: Satisfies required sorting and top-10 limit while adding `id ASC`
  as deterministic tie-breaker for fully-equal rows.
- **Alternatives considered**:
  - Sorting in Python after full-table fetch: rejected due to unnecessary memory
    use and slower behavior on larger tables.

## Decision 3: Ranking Computation Location

- **Decision**: Compute `rank` in application code after query retrieval,
  assigning 1..N in returned order.
- **Rationale**: Simple, explicit behavior that keeps SQL portable and easy to
  reason about.
- **Alternatives considered**:
  - SQL window functions for rank: rejected as overkill for this scope and less
    readable for beginners.

## Decision 4: Empty-State Contract

- **Decision**: Return HTTP 200 with `{ "scores": [] }` when no rows exist.
- **Rationale**: Predictable schema allows frontend to render empty state
  without conditional response-shape logic.
- **Alternatives considered**:
  - HTTP 204 No Content: rejected because it removes response body consistency.

## Decision 5: Error Handling Contract

- **Decision**: For DB read failures, return HTTP 500 with
  `{ "error": "Failed to load leaderboard scores." }`.
- **Rationale**: Consistent safe error payload, no leakage of internal exceptions.
- **Alternatives considered**:
  - Return raw sqlite exception text: rejected for safety and API stability.

## Decision 6: Frontend Screen Integration

- **Decision**: Add a leaderboard overlay/screen in `backend/templates/index.html`
  reachable from the win screen via a "View Leaderboard" button.
- **Rationale**: Matches requested flow after game completion and preserves the
  existing single-file frontend architecture.
- **Alternatives considered**:
  - New standalone leaderboard route/page: rejected because constitution requires
    a single embedded HTML/CSS/JS frontend file.

## Decision 7: Frontend Data Rendering Pattern

- **Decision**: Fetch leaderboard data via `fetch('/api/scores')`, then render a
  styled `<table>` with columns Rank, Name, Moves, Time, Created At.
- **Rationale**: Tabular structure is natural for ranked score data and easy to
  scan.
- **Alternatives considered**:
  - Card/grid layout: rejected because ranking and numeric comparison are less
    clear than table rows.

## Decision 8: Frontend Empty and Error States

- **Decision**: Render dedicated messages:
  - Empty: "No scores yet. Be the first!"
  - Error: "Could not load leaderboard. Please try again."
- **Rationale**: Provides user feedback for first-run and failure conditions.
- **Alternatives considered**:
  - Silent no-op on empty/error: rejected due to poor UX and debugging opacity.

## Decision 9: Test Strategy

- **Decision**: Add tests covering:
  - Service sorting/top-10 and empty reads in `tests/unit/test_leaderboard.py`.
  - Endpoint response shape, sorting order, empty state in
    `tests/contract/test_get_scores.py`.
  - Frontend leaderboard marker presence (button/container/table IDs) in
    `tests/ui/test_index_route.py`.
- **Rationale**: Splits persistence logic, API contract, and UI structure checks
  into the most appropriate test layers.
- **Alternatives considered**:
  - Contract tests only: rejected because service-level sorting logic deserves
    direct unit coverage.
