# Feature Specification: Random Pokemon Game Setup Endpoint

**Feature Branch**: `002-random-pokemon-endpoint`  
**Created**: 2026-03-15  
**Status**: Draft  
**Input**: User description: "Feature 1: Fetch random Pokemon from PokeAPI. Create a Flask endpoint GET /api/game/new that fetches 8 random Pokemon from PokeAPI, creates pairs, shuffles them, and returns the list with name and sprite_url for each card."

## User Scenarios & Testing *(mandatory)*

<!--
  IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance.
  Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them,
  you should still have a viable MVP (Minimum Viable Product) that delivers value.
  
  Assign priorities (P1, P2, P3, etc.) to each story, where P1 is the most critical.
  Think of each story as a standalone slice of functionality that can be:
  - Developed independently
  - Tested independently
  - Deployed independently
  - Demonstrated to users independently
-->

### User Story 1 - Get New Shuffled Card Set (Priority: P1)

As a game client, I want to request a new game card set so I can start a memory
match session.

**Why this priority**: This endpoint is the foundation for gameplay and blocks
all other game features.

**Independent Test**: Call `GET /api/game/new` and verify the response includes
16 cards (8 pairs), each card with `name` and `sprite_url`, in shuffled order.

**Acceptance Scenarios**:

1. **Given** the API is available, **When** the client requests
  `GET /api/game/new`, **Then** the API returns a JSON list of cards where
  each card includes `name` and `sprite_url`.
2. **Given** a successful response, **When** card counts are validated,
  **Then** there are exactly 16 cards representing 8 Pokemon pairs.
3. **Given** a successful response, **When** pair counts are validated,
  **Then** each Pokemon appears exactly twice.

---

### User Story 2 - Handle Upstream API Failures (Priority: P2)

As a game client, I want clear error responses when Pokemon data cannot be
fetched so I can show a retry message.

**Why this priority**: External API dependency failures are expected and must be
handled predictably.

**Independent Test**: Simulate PokeAPI failure and verify endpoint returns a
non-2xx error with an actionable error message.

**Acceptance Scenarios**:

1. **Given** PokeAPI is unavailable, **When** the client calls
  `GET /api/game/new`, **Then** the endpoint returns an error response with
  failure reason and retry-safe behavior.

---

### User Story 3 - Return Randomized Board Order (Priority: P3)

As a game client, I want card order randomized between requests so each new game
feels different.

**Why this priority**: Randomized layout improves replayability but depends on
core endpoint behavior from User Story 1.

**Independent Test**: Call endpoint multiple times and verify card order is not
identical for most consecutive responses under test conditions.

**Acceptance Scenarios**:

1. **Given** two consecutive successful requests, **When** card sequences are
  compared, **Then** order differs in most runs.

---

### Edge Cases

- If a fetched Pokemon does not include a usable sprite URL, it is excluded and
  replaced by another random Pokemon.
- If duplicate Pokemon are drawn while building the 8 unique seeds, duplicates
  are retried until uniqueness is met.
- If PokeAPI times out or returns non-success status, endpoint returns a clear
  recoverable error response.
- If fewer than 8 valid Pokemon can be assembled in configured retry limit,
  endpoint fails safely with explanatory error payload.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST expose `GET /api/game/new` on the Flask backend.
- **FR-002**: `GET /api/game/new` MUST fetch Pokemon data from PokeAPI as the
  primary source.
- **FR-003**: System MUST select 8 unique Pokemon for each new-game payload.
- **FR-004**: System MUST create paired cards so each selected Pokemon appears
  exactly twice in the returned list.
- **FR-005**: System MUST shuffle cards before returning them.
- **FR-006**: System MUST return 16 cards per request when successful.
- **FR-007**: Each returned card MUST include `name` and `sprite_url` fields.
- **FR-008**: System MUST return a non-success response with structured error
  details when Pokemon retrieval or payload assembly fails.
- **FR-009**: System MUST exclude Pokemon entries without usable sprite images
  and continue sampling replacements.
- **FR-010**: System MUST include automated pytest coverage for success path,
  pair integrity, shuffle behavior, and error handling.

### Technical Constraints *(mandatory)*

- **TC-001**: Implementation MUST use Python with `uv` for dependency management and execution.
- **TC-002**: Backend MUST use Flask.
- **TC-003**: Frontend MUST be a single HTML file with embedded CSS/JS served by Flask.
- **TC-004**: Persistent data MUST use SQLite.
- **TC-005**: Pokemon data MUST be fetched from `https://pokeapi.co`.
- **TC-006**: Authentication MUST NOT be implemented unless explicitly requested by a constitution amendment.
- **TC-007**: Every feature MUST include corresponding pytest tests.

### Key Entities *(include if feature involves data)*

- **PokemonSeed**: One unique Pokemon selected for the board; attributes:
  `pokemon_id`, `name`, `sprite_url`.
- **GameCard**: One returned card entry; attributes: `name`, `sprite_url`.
- **NewGameResponse**: API response payload containing a shuffled `cards` list
  and optional metadata such as card count.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of successful requests return exactly 16 cards (8 pairs).
- **SC-002**: 100% of successful responses include `name` and `sprite_url` for
  every card.
- **SC-003**: 100% of successful responses contain exactly two cards per unique
  Pokemon name.
- **SC-004**: In at least 80% of consecutive request comparisons in test runs,
  card order differs.
- **SC-005**: 100% of simulated upstream API failures return a structured
  non-success response without server crash.
