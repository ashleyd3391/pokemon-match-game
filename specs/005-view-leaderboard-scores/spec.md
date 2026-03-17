# Feature Specification: View Leaderboard Scores

**Feature Branch**: `004-view-leaderboard-scores`  
**Created**: 2026-03-16  
**Status**: Draft  
**Input**: User description: "Feature 4: View the leaderboard scores. Create a Flask endpoint GET /api/scores that retrieves the top 10 scores from the SQLite leaderboard table. Scores should be ordered by fewest moves first, then fastest time as a tiebreaker. Return the results as JSON with rank, name, moves, time_seconds, and created_at for each entry. Handle the case where no scores exist yet and return an empty list. Update the frontend to show a leaderboard screen after the win screen where the player can see the top 10 scores. Include pytest tests for sorting, empty state, and the endpoint response."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Retrieve Top 10 Scores (Priority: P1)

As a player, I want to request leaderboard data from the backend so I can see
who has the best game performance.

**Why this priority**: This endpoint is the foundation for viewing leaderboard
scores in the UI.

**Independent Test**: Call `GET /api/scores` with seeded DB rows and verify the
response contains at most 10 scores ordered by `moves ASC`, then
`time_seconds ASC`.

**Acceptance Scenarios**:

1. **Given** leaderboard data exists, **When** the client calls `GET /api/scores`,
   **Then** the API returns HTTP 200 with a JSON list of top 10 entries.
2. **Given** two rows have equal `moves`, **When** the API returns results,
   **Then** the row with lower `time_seconds` appears first.
3. **Given** more than 10 rows exist, **When** the API returns results,
   **Then** only the best 10 rows are included.

---

### User Story 2 - Show Empty Leaderboard State (Priority: P2)

As a player, I want a predictable empty-state response when no scores exist,
so the app can render a friendly message instead of failing.

**Why this priority**: Empty-state handling is essential for first-time users
and prevents frontend errors.

**Independent Test**: Call `GET /api/scores` against an empty leaderboard table
and verify the response contains an empty list.

**Acceptance Scenarios**:

1. **Given** no leaderboard rows exist, **When** `GET /api/scores` is called,
   **Then** HTTP 200 is returned with `scores: []`.
2. **Given** an empty response, **When** the frontend leaderboard screen opens,
   **Then** it displays a clear "no scores yet" message.

---

### User Story 3 - View Leaderboard Screen After Win (Priority: P3)

As a player, I want to view the leaderboard from the win flow so I can compare
my result against top scores.

**Why this priority**: This is the user-visible integration that completes the
leaderboard viewing feature.

**Independent Test**: Complete a game, transition from win screen to
leaderboard screen, verify top 10 rows render with rank/name/moves/time/date.

**Acceptance Scenarios**:

1. **Given** the player has reached the win screen, **When** they choose to
   view leaderboard, **Then** the frontend calls `GET /api/scores`.
2. **Given** leaderboard data is returned, **When** the leaderboard screen
   renders, **Then** each row shows `rank`, `name`, `moves`, `time_seconds`,
   and `created_at`.
3. **Given** API call fails, **When** leaderboard screen loads,
   **Then** a user-friendly error message is shown.

---

### Edge Cases

- What happens when leaderboard has fewer than 10 rows?
  Return all available rows with correct ranking.
- What happens when `moves` and `time_seconds` are both equal for two rows?
  Ordering remains deterministic (implementation may use `id ASC` as final tie-breaker).
- What happens when `GET /api/scores` encounters a database read error?
  Return HTTP 500 with a safe JSON error message.
- What happens when `created_at` contains timezone suffix `Z`?
  Return value as stored; frontend renders raw value or formatted text consistently.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST expose `GET /api/scores`.
- **FR-002**: `GET /api/scores` MUST return at most 10 leaderboard rows.
- **FR-003**: Rows MUST be sorted by `moves` ascending, then `time_seconds`
  ascending.
- **FR-004**: Successful response entries MUST include `rank`, `name`, `moves`,
  `time_seconds`, and `created_at`.
- **FR-005**: Ranks MUST start at 1 and increment sequentially in returned order.
- **FR-006**: If no rows exist, endpoint MUST return HTTP 200 with an empty list.
- **FR-007**: Frontend win flow MUST provide a leaderboard screen that fetches
  `GET /api/scores` and renders the returned top 10 list.
- **FR-008**: Frontend leaderboard screen MUST show an explicit empty-state
  message when no scores are returned.
- **FR-009**: Endpoint failures MUST return structured JSON error responses.
- **FR-010**: System MUST include pytest coverage for sorting behavior, empty
  state, and endpoint response shape.

### Technical Constraints *(mandatory)*

- **TC-001**: Implementation MUST use Python with `uv` for dependency management and execution.
- **TC-002**: Backend MUST use Flask.
- **TC-003**: Frontend MUST remain a single HTML file with embedded CSS/JS served by Flask.
- **TC-004**: Persistent data MUST use SQLite and the existing `leaderboard` table.
- **TC-005**: Pokemon data MUST continue to be fetched from `https://pokeapi.co` for Pokemon features.
- **TC-006**: Authentication MUST NOT be implemented.
- **TC-007**: Every feature MUST include corresponding pytest tests.

### Key Entities *(include if feature involves data)*

- **LeaderboardRow**: Persisted row from SQLite with `id`, `name`, `moves`,
  `time_seconds`, `created_at`.
- **RankedLeaderboardEntry**: API response row including `rank`, `name`,
  `moves`, `time_seconds`, `created_at`.
- **LeaderboardResponse**: Successful response containing `scores` list of
  `RankedLeaderboardEntry`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `GET /api/scores` returns HTTP 200 and a `scores` array with at
  most 10 entries.
- **SC-002**: Pytest verifies sorting precedence: lower `moves` beats higher,
  and for equal `moves`, lower `time_seconds` beats higher.
- **SC-003**: Pytest verifies empty-table behavior returns HTTP 200 with
  `scores: []`.
- **SC-004**: Frontend renders leaderboard screen after win and shows top 10,
  empty, and error states in manual validation.
