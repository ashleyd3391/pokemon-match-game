# Tasks: Save Completed Game Score to Leaderboard

**Input**: Design documents from `/specs/004-save-score-leaderboard/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are REQUIRED. Every feature MUST include corresponding pytest tasks and passing coverage.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Add score endpoint/service scaffolding and test files.

- [x] T001 Create score API module scaffold in `backend/api/scores.py`
- [x] T002 Create leaderboard service module scaffold in `backend/services/leaderboard.py`
- [x] T003 [P] Create contract test file scaffold in `tests/contract/test_post_scores.py`
- [x] T004 [P] Create unit test file scaffold in `tests/unit/test_leaderboard.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Wire routing and SQLite table initialization before story-specific behavior.

**CRITICAL**: No user story work starts before this phase is complete.

- [x] T005 Register `scores` blueprint in `backend/app.py`
- [x] T006 Implement SQLite connection helper in `backend/services/leaderboard.py` using stdlib `sqlite3`
- [x] T007 Implement idempotent table initializer `CREATE TABLE IF NOT EXISTS leaderboard (...)` in `backend/services/leaderboard.py`
- [x] T008 Add app config support for leaderboard DB path (for example `LEADERBOARD_DB_PATH`) in `backend/app.py`
- [x] T009 Ensure table initialization is called during app startup or first write path in `backend/services/leaderboard.py`

**Checkpoint**: Endpoint is routable and DB/table setup path is ready.

---

## Phase 3: User Story 1 - Save a Valid Completed Score (Priority: P1) MVP

**Goal**: Accept valid score JSON and persist it to `leaderboard`, returning HTTP 201 with saved score.

**Independent Test**: `POST /api/scores` with valid payload returns `201` with saved score object (`id`, `name`, `moves`, `time_seconds`, `created_at`).

### Tests for User Story 1 (REQUIRED)

- [x] T010 [P] [US1] Add contract test for successful `POST /api/scores` response status and payload shape in `tests/contract/test_post_scores.py`
- [x] T011 [P] [US1] Add contract test asserting response maps request fields (`player_name` -> `name`, `move_count` -> `moves`) in `tests/contract/test_post_scores.py`
- [x] T012 [P] [US1] Add unit test asserting table initialization creates `leaderboard` schema in `tests/unit/test_leaderboard.py`
- [x] T013 [P] [US1] Add unit test asserting insert returns row with generated `id` and `created_at` in `tests/unit/test_leaderboard.py`

### Implementation for User Story 1

- [x] T014 [US1] Implement insert function in `backend/services/leaderboard.py` to save `name`, `moves`, `time_seconds`, `created_at`
- [x] T015 [US1] Implement `POST /api/scores` success path in `backend/api/scores.py`
- [x] T016 [US1] Return normalized `201` JSON payload `{ "score": { ... } }` in `backend/api/scores.py`
- [x] T017 [US1] Ensure timestamp generation (`created_at`) is server-side in `backend/services/leaderboard.py`

**Checkpoint**: Valid score submissions persist and return expected success payload.

---

## Phase 4: User Story 2 - Reject Invalid Score Payloads (Priority: P2)

**Goal**: Reject malformed JSON/input with deterministic `400` errors.

**Independent Test**: Invalid payloads (missing fields, wrong types, bounds violations, invalid JSON/content-type) return `400` with JSON `error`.

### Tests for User Story 2 (REQUIRED)

- [x] T018 [P] [US2] Add contract test for missing required fields returning `400` in `tests/contract/test_post_scores.py`
- [x] T019 [P] [US2] Add contract test for invalid `player_name` (empty/whitespace) returning `400` in `tests/contract/test_post_scores.py`
- [x] T020 [P] [US2] Add contract test for invalid `move_count` type/bounds returning `400` in `tests/contract/test_post_scores.py`
- [x] T021 [P] [US2] Add contract test for invalid `time_seconds` type/bounds returning `400` in `tests/contract/test_post_scores.py`
- [x] T022 [P] [US2] Add contract test for invalid JSON body returning `400` in `tests/contract/test_post_scores.py`
- [x] T023 [P] [US2] Add contract test for non-JSON content type returning `400` in `tests/contract/test_post_scores.py`

### Implementation for User Story 2

- [x] T024 [US2] Implement request content-type and JSON parsing checks in `backend/api/scores.py`
- [x] T025 [US2] Implement payload required-field checks in `backend/api/scores.py`
- [x] T026 [US2] Implement validation rules for `player_name`, `move_count`, and `time_seconds` in `backend/api/scores.py`
- [x] T027 [US2] Return structured `400` payloads with actionable `error` messages in `backend/api/scores.py`

**Checkpoint**: Invalid requests are blocked before DB write and return stable `400` errors.

---

## Phase 5: User Story 3 - Handle Database Save Failures Safely (Priority: P3)

**Goal**: Return safe `500` JSON errors when database write path fails.

**Independent Test**: Simulated insert failure returns `500` with safe error payload; process remains stable.

### Tests for User Story 3 (REQUIRED)

- [x] T028 [P] [US3] Add contract test simulating service insert failure returning `500` in `tests/contract/test_post_scores.py`
- [x] T029 [P] [US3] Add contract test asserting `500` response does not leak internal exception details in `tests/contract/test_post_scores.py`
- [x] T030 [P] [US3] Add unit test for sqlite insert exception handling path in `tests/unit/test_leaderboard.py`

### Implementation for User Story 3

- [x] T031 [US3] Add service-level exception mapping/raising in `backend/services/leaderboard.py`
- [x] T032 [US3] Add endpoint-level exception handling and `500` response mapping in `backend/api/scores.py`
- [x] T033 [US3] Return consistent safe error payload `{ "error": "Failed to save score." }` on DB failures in `backend/api/scores.py`

**Checkpoint**: Persistence failures return predictable `500` responses without crashes.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final verification and minimal docs updates.

- [x] T034 [P] Add endpoint summary for `POST /api/scores` in `README.md`
- [x] T035 [P] Validate quickstart examples for Feature 004 in `specs/004-save-score-leaderboard/quickstart.md`
- [x] T036 [P] Ensure test fixtures isolate DB path per test run (temporary sqlite file) in `tests/conftest.py` or feature test fixtures
- [x] T037 Run feature test set: `uv run pytest tests/unit/test_leaderboard.py tests/contract/test_post_scores.py`
- [x] T038 Run full suite: `uv run pytest`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Start immediately.
- **Foundational (Phase 2)**: Depends on setup completion and blocks story work.
- **User Stories (Phases 3-5)**: Depend on foundational completion.
- **Polish (Phase 6)**: Depends on all stories completed.

### User Story Dependencies

- **US1 (P1)**: First deliverable, independent of later stories.
- **US2 (P2)**: Builds on US1 endpoint path and adds validation hardening.
- **US3 (P3)**: Builds on US1 insert path and adds failure behavior.

### Within Each User Story

- Write tests first and confirm they fail.
- Implement route/service logic.
- Re-run focused tests for that story.
- Proceed only after checkpoint passes.

### Parallel Opportunities

- `T003` and `T004` can run in parallel.
- `T010` to `T013` can run in parallel.
- `T018` to `T023` can run in parallel.
- `T028` to `T030` can run in parallel.
- `T034` to `T036` can run in parallel.

---

## Parallel Example: User Story 2

```bash
# Parallel validation tests
Task: T018 tests/contract/test_post_scores.py
Task: T019 tests/contract/test_post_scores.py
Task: T020 tests/contract/test_post_scores.py
Task: T021 tests/contract/test_post_scores.py
Task: T022 tests/contract/test_post_scores.py
Task: T023 tests/contract/test_post_scores.py
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 and Phase 2.
2. Deliver Phase 3 (US1).
3. Validate a complete successful save path (`POST /api/scores` -> DB insert -> `201`).

### Incremental Delivery

1. Add US1 success behavior.
2. Add US2 validation/error behavior.
3. Add US3 persistence-failure safety.
4. Complete polish and run full tests.

### Parallel Team Strategy

1. Developer A: `backend/services/leaderboard.py`
2. Developer B: `backend/api/scores.py`
3. Developer C: `tests/contract/test_post_scores.py` and `tests/unit/test_leaderboard.py`

---

## Notes

- Use stdlib `sqlite3` only for this feature (no ORM).
- Keep DB logic in `backend/services/leaderboard.py` as required.
- Ensure persisted columns use requested names: `id`, `name`, `moves`, `time_seconds`, `created_at`.
- Do not add authentication or unrelated endpoints.
