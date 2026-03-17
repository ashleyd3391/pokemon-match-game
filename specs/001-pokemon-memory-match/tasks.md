# Tasks: Pokemon Memory Match

**Input**: Design documents from `/specs/001-pokemon-memory-match/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are REQUIRED. Every feature MUST include corresponding pytest tasks and passing coverage.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and baseline project structure.

- [ ] T001 Create backend and test directory structure in `backend/` and `tests/`
- [ ] T002 Initialize uv project metadata and dependencies in `pyproject.toml`
- [ ] T003 [P] Add Flask app entrypoint skeleton in `backend/app.py`
- [ ] T004 [P] Add API package initializers in `backend/api/__init__.py`
- [ ] T005 [P] Add model package initializers in `backend/models/__init__.py`
- [ ] T006 [P] Add service package initializers in `backend/services/__init__.py`
- [ ] T007 [P] Add pytest configuration and shared fixtures in `tests/conftest.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core backend and data infrastructure required before any user story implementation.

**CRITICAL**: No user story work can begin until this phase is complete.

- [ ] T008 Implement SQLite connection and schema bootstrap in `backend/models/db.py`
- [ ] T009 Implement leaderboard persistence model methods in `backend/models/leaderboard.py`
- [ ] T010 [P] Implement score calculation service in `backend/services/score_service.py`
- [ ] T011 [P] Implement PokeAPI fetch and random selection service in `backend/services/pokeapi_client.py`
- [ ] T012 Implement game board creation and shuffle service in `backend/services/game_service.py`
- [ ] T013 Implement leaderboard read/write service in `backend/services/leaderboard_service.py`
- [ ] T014 Wire Flask blueprint registration and app factory setup in `backend/app.py`
- [ ] T015 Add API error response helpers for validation and upstream failures in `backend/api/errors.py`
- [ ] T016 Add test database fixture and cleanup lifecycle in `tests/conftest.py`

**Checkpoint**: Foundation ready; user story implementation can proceed.

---

## Phase 3: User Story 1 - Play And Complete A Match Game (Priority: P1) MVP

**Goal**: Deliver playable memory-match board creation and match-turn behavior support APIs.

**Independent Test**: `GET /api/game/new` returns shuffled paired cards from PokeAPI data with valid payload and handles upstream failure.

### Tests for User Story 1 (REQUIRED)

- [ ] T017 [P] [US1] Add contract test for new game endpoint success in `tests/contract/test_get_new_game.py`
- [ ] T018 [P] [US1] Add contract test for PokeAPI failure mapping to 502 in `tests/contract/test_get_new_game.py`
- [ ] T019 [P] [US1] Add unit test for pair generation and shuffle rules in `tests/unit/test_game_service.py`
- [ ] T020 [P] [US1] Add unit test for PokeAPI duplicate handling in `tests/unit/test_pokeapi_client.py`
- [ ] T021 [US1] Add integration test for game setup payload validity in `tests/integration/test_game_flow.py`

### Implementation for User Story 1

- [ ] T022 [US1] Implement `GET /api/game/new` route in `backend/api/game.py`
- [ ] T023 [US1] Connect game route to PokeAPI and game services in `backend/api/game.py`
- [ ] T024 [US1] Implement frontend game board rendering and flip interaction in `backend/templates/index.html`
- [ ] T025 [US1] Implement frontend two-card lock behavior for pending evaluation in `backend/templates/index.html`
- [ ] T026 [US1] Implement frontend match/non-match reveal timing behavior in `backend/templates/index.html`
- [ ] T027 [US1] Implement frontend completion detection and final metrics capture in `backend/templates/index.html`
- [ ] T028 [US1] Add recoverable UI error state for failed game setup in `backend/templates/index.html`

**Checkpoint**: User Story 1 is fully playable and independently testable.

---

## Phase 4: User Story 2 - Save Score To Leaderboard (Priority: P2)

**Goal**: Save completed game score with validation and durable persistence.

**Independent Test**: Submitting valid result data to `POST /api/leaderboard` stores one row and returns saved entry; invalid payload is rejected.

### Tests for User Story 2 (REQUIRED)

- [ ] T029 [P] [US2] Add contract test for leaderboard submit success in `tests/contract/test_post_leaderboard.py`
- [ ] T030 [P] [US2] Add contract test for leaderboard submit validation failure in `tests/contract/test_post_leaderboard.py`
- [ ] T031 [P] [US2] Add unit tests for score calculation bounds in `tests/unit/test_score_service.py`
- [ ] T032 [US2] Add integration test for score submit persistence in `tests/integration/test_leaderboard_flow.py`

### Implementation for User Story 2

- [ ] T033 [US2] Implement `POST /api/leaderboard` route in `backend/api/leaderboard.py`
- [ ] T034 [US2] Add request validation and normalization for player submissions in `backend/api/leaderboard.py`
- [ ] T035 [US2] Persist leaderboard entries via leaderboard service in `backend/services/leaderboard_service.py`
- [ ] T036 [US2] Add frontend score submission flow after game completion in `backend/templates/index.html`
- [ ] T037 [US2] Add frontend validation message for invalid player name input in `backend/templates/index.html`

**Checkpoint**: User Stories 1 and 2 both work independently.

---

## Phase 5: User Story 3 - View Leaderboard (Priority: P3)

**Goal**: Show top ranked leaderboard entries from persisted results.

**Independent Test**: `GET /api/leaderboard?limit=10` returns ranked entries and frontend displays leaderboard with empty-state handling.

### Tests for User Story 3 (REQUIRED)

- [ ] T038 [P] [US3] Add contract test for leaderboard retrieval shape and ordering in `tests/contract/test_get_leaderboard.py`
- [ ] T039 [P] [US3] Add unit test for leaderboard sorting and limit behavior in `tests/unit/test_leaderboard_service.py`
- [ ] T040 [US3] Add integration test for empty-state and populated leaderboard retrieval in `tests/integration/test_leaderboard_flow.py`

### Implementation for User Story 3

- [ ] T041 [US3] Implement `GET /api/leaderboard` route in `backend/api/leaderboard.py`
- [ ] T042 [US3] Implement leaderboard query and ranking in `backend/services/leaderboard_service.py`
- [ ] T043 [US3] Implement frontend leaderboard screen and top-score rendering in `backend/templates/index.html`
- [ ] T044 [US3] Implement frontend empty-state message for no leaderboard entries in `backend/templates/index.html`
- [ ] T045 [US3] Add frontend restart game action from leaderboard view in `backend/templates/index.html`

**Checkpoint**: All user stories are independently functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final quality pass across all stories.

- [ ] T046 [P] Add documentation updates for setup/run/test commands in `README.md`
- [ ] T047 Verify quickstart scenarios against implementation in `specs/001-pokemon-memory-match/quickstart.md`
- [ ] T048 [P] Refine API response consistency with contract in `backend/api/game.py` and `backend/api/leaderboard.py`
- [ ] T049 [P] Add additional regression tests for edge cases in `tests/integration/test_game_flow.py`
- [ ] T050 Run full test suite and fix failures via `uv run pytest`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies; can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion; blocks all user stories.
- **User Stories (Phase 3+)**: Depend on Foundational completion.
- **Polish (Phase 6)**: Depends on completion of all targeted user stories.

### User Story Dependencies

- **US1 (P1)**: Starts immediately after Foundational phase.
- **US2 (P2)**: Depends on US1 completion for score submission trigger in UI.
- **US3 (P3)**: Depends on US2 because meaningful leaderboard requires saved scores.

### Within Each User Story

- Write tests first and confirm they fail before implementing.
- Implement services and endpoints before UI integration that depends on them.
- Complete route validation before persistence.

### Parallel Opportunities

- Setup tasks `T003` to `T007` can run in parallel.
- Foundational tasks `T010` and `T011` can run in parallel.
- Contract and unit tests inside each story marked `[P]` can run in parallel.
- UI tasks and some backend refinements can run in parallel once endpoint contracts are stable.

---

## Parallel Example: User Story 1

```bash
# Parallel test authoring
Task: T017 tests/contract/test_get_new_game.py
Task: T019 tests/unit/test_game_service.py
Task: T020 tests/unit/test_pokeapi_client.py

# Parallel implementation once API response shape is fixed
Task: T024 backend/templates/index.html
Task: T028 backend/templates/index.html
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 and Phase 2.
2. Deliver Phase 3 (US1).
3. Validate gameplay API and flip/match behavior.
4. Demo playable game loop before leaderboard features.

### Incremental Delivery

1. Add US1 gameplay.
2. Add US2 score submission and persistence.
3. Add US3 leaderboard browsing.
4. Perform polish and full regression pass.

### Parallel Team Strategy

1. Developer A: backend API/services for current phase.
2. Developer B: frontend single-file UI work for current phase.
3. Developer C: tests (contract/unit/integration) for current phase.

---

## Notes

- [P] tasks are parallelizable and should avoid same-file merge conflicts.
- Keep frontend changes inside one file: `backend/templates/index.html`.
- Maintain minimal dependency policy; prefer standard library and existing packages.
- Do not introduce authentication.
