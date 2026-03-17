# Feature Specification: Save Completed Game Score to Leaderboard

**Feature Branch**: `004-save-score-leaderboard`  
**Created**: 2026-03-16  
**Status**: Draft  
**Input**: User description: "Feature 3: Save a completed game score to the leaderboard. Create a Flask endpoint POST /api/scores that accepts a JSON body with player name, move count, and time in seconds. Validate the input and save the score to a SQLite database table called leaderboard. Return a success response with the saved score. Handle invalid input with appropriate error responses. Include pytest tests for input validation, successful saves, and error handling."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Save a Valid Completed Score (Priority: P1)

As a player, I want my completed game score saved when I submit my name,
move count, and time, so I can appear on the leaderboard.

**Why this priority**: This is the core business outcome of the feature.
Without score persistence, there is no leaderboard value.

**Independent Test**: Send `POST /api/scores` with valid JSON and verify a
successful response containing the saved score fields.

**Acceptance Scenarios**:

1. **Given** a completed game score with valid `player_name`, `move_count`,
   and `time_seconds`, **When** the client submits `POST /api/scores`,
   **Then** the API returns a success response including the saved score.
2. **Given** a successful save response, **When** the response body is
   inspected, **Then** it contains the submitted score values and a database
   identifier for the saved row.

---

### User Story 2 - Reject Invalid Score Payloads (Priority: P2)

As a client developer, I want clear validation errors for malformed score
payloads, so I can correct user input and retry.

**Why this priority**: Validation prevents bad data from polluting the
leaderboard and is necessary for reliable client behavior.

**Independent Test**: Send invalid `POST /api/scores` payloads (missing
fields, wrong types, out-of-range values) and verify 4xx responses with
error details.

**Acceptance Scenarios**:

1. **Given** the request body is missing one or more required fields,
   **When** `POST /api/scores` is called, **Then** the API returns HTTP 400
   with an error message explaining the missing/invalid fields.
2. **Given** the request body contains invalid data types (for example,
   `move_count` is a string), **When** `POST /api/scores` is called,
   **Then** the API returns HTTP 400 with a structured validation error.
3. **Given** the request body is not valid JSON, **When** `POST /api/scores`
   is called, **Then** the API returns HTTP 400 with an invalid JSON error.

---

### User Story 3 - Handle Database Save Failures Safely (Priority: P3)

As an operator, I want graceful server error handling when the leaderboard
cannot be written, so clients receive a predictable error and the app does
not crash.

**Why this priority**: Persistence failures are lower-frequency but critical
for production stability and debuggability.

**Independent Test**: Simulate a SQLite write failure and verify the endpoint
returns a 5xx JSON error response without exposing internals.

**Acceptance Scenarios**:

1. **Given** a valid score payload, **When** the database insert operation
   fails, **Then** `POST /api/scores` returns HTTP 500 with a generic
   error message and no stack trace.
2. **Given** repeated save failures, **When** multiple requests are sent,
   **Then** each response remains a structured JSON error and the Flask
   process continues running.

---

### Edge Cases

- What happens when `player_name` is empty or whitespace only?
  Request is rejected with HTTP 400 validation error.
- What happens when `player_name` exceeds max allowed length?
  Request is rejected with HTTP 400 validation error.
- What happens when `move_count` is zero, negative, or non-integer?
  Request is rejected with HTTP 400 validation error.
- What happens when `time_seconds` is negative or non-integer?
  Request is rejected with HTTP 400 validation error.
- What happens when additional unknown fields are included?
  Unknown fields are ignored or rejected consistently (implementation must
  define one behavior and tests must lock it in).
- What happens when request `Content-Type` is not `application/json`?
  Request is rejected with HTTP 400 validation error.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST expose `POST /api/scores` to accept leaderboard
  score submissions.
- **FR-002**: `POST /api/scores` request body MUST accept JSON with required
  fields: `player_name`, `move_count`, and `time_seconds`.
- **FR-003**: System MUST validate `player_name` as a non-empty string after
  trimming whitespace.
- **FR-004**: System MUST validate `move_count` as an integer greater than 0.
- **FR-005**: System MUST validate `time_seconds` as an integer greater than
  or equal to 0.
- **FR-006**: For valid input, system MUST save the score to a SQLite table
  named `leaderboard`.
- **FR-007**: The `leaderboard` row MUST include at least: `id`,
  `player_name`, `move_count`, and `time_seconds`.
- **FR-008**: On successful save, system MUST return HTTP 201 with JSON
  containing the saved score fields.
- **FR-009**: For validation failures, system MUST return HTTP 400 with a
  JSON error payload describing the issue.
- **FR-010**: For persistence failures, system MUST return HTTP 500 with a
  safe JSON error payload.
- **FR-011**: System MUST include pytest coverage for valid saves, invalid
  input handling, and error handling paths.

### Technical Constraints *(mandatory)*

- **TC-001**: Implementation MUST use Python with `uv` for dependency
  management and execution.
- **TC-002**: Backend MUST use Flask.
- **TC-003**: Frontend MUST remain a single HTML file with embedded CSS/JS
  served by Flask (this feature adds backend endpoint/database behavior only).
- **TC-004**: Persistent data MUST use SQLite; this feature MUST use a SQLite
  table named `leaderboard` for score storage.
- **TC-005**: Pokemon data MUST continue to be fetched from
  `https://pokeapi.co` for Pokemon-related features; this score endpoint does
  not bypass or replace that rule.
- **TC-006**: Authentication MUST NOT be implemented.
- **TC-007**: Every feature MUST include corresponding pytest tests.

### Key Entities *(include if feature involves data)*

- **LeaderboardScore**: Represents one saved completed game score with
  `id` (integer), `player_name` (string), `move_count` (integer), and
  `time_seconds` (integer).
- **ScoreSubmissionPayload**: Represents incoming JSON payload for
  `POST /api/scores` with required fields `player_name`, `move_count`, and
  `time_seconds`.
- **ScoreErrorResponse**: Represents error payload for invalid input or save
  failures with at least an `error` string message.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `POST /api/scores` with valid payload returns HTTP 201 and JSON
  containing `id`, `player_name`, `move_count`, and `time_seconds`.
- **SC-002**: At least 3 invalid-input test cases (missing fields, wrong type,
  out-of-range values) return HTTP 400 with structured JSON errors.
- **SC-003**: Simulated database write failure returns HTTP 500 with JSON
  error response and no unhandled exception.
- **SC-004**: All new tests for this feature pass under `uv run pytest`.
