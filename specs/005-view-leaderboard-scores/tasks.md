# Tasks: View Leaderboard Scores

**Input**: Design documents from `/specs/005-view-leaderboard-scores/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are REQUIRED. Every feature MUST include corresponding pytest tasks and passing coverage.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Prepare endpoint/test/UI scaffolding for leaderboard read flow.

- [x] T001 Create GET-scores contract test scaffold in `tests/contract/test_get_scores.py`
- [x] T002 Create additional unit test scaffold entries for leaderboard reads in `tests/unit/test_leaderboard.py`
- [x] T003 [P] Add leaderboard UI marker test stubs to `tests/ui/test_index_route.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Add reusable top-10 query logic and endpoint wiring for reads.

**CRITICAL**: No user story work starts before this phase is complete.

- [x] T004 Implement leaderboard read service function (top 10 query) in `backend/services/leaderboard.py`
- [x] T005 Add deterministic SQL ordering (`moves ASC`, `time_seconds ASC`, `id ASC`) and `LIMIT 10` in `backend/services/leaderboard.py`
- [x] T006 Implement `GET /api/scores` route in `backend/api/scores.py`
- [x] T007 Add route-level safe error mapping for read failures (`500`) in `backend/api/scores.py`

**Checkpoint**: API read path exists and service query logic is reusable.

---

## Phase 3: User Story 1 - Retrieve Top 10 Scores (Priority: P1) MVP

**Goal**: Return ranked top 10 scores in sorted order.

**Independent Test**: Seed leaderboard table, call `GET /api/scores`, verify
HTTP 200, max 10 entries, sorted by moves then time, and response shape fields.

### Tests for User Story 1 (REQUIRED)

- [x] T008 [P] [US1] Add unit test for sort order (`moves`, then `time_seconds`) in `tests/unit/test_leaderboard.py`
- [x] T009 [P] [US1] Add unit test for top-10 limiting behavior in `tests/unit/test_leaderboard.py`
- [x] T010 [P] [US1] Add contract test for `GET /api/scores` success response shape in `tests/contract/test_get_scores.py`
- [x] T011 [P] [US1] Add contract test asserting ranking starts at 1 and increments sequentially in `tests/contract/test_get_scores.py`
- [x] T012 [P] [US1] Add contract test asserting sorted tie-break behavior in `tests/contract/test_get_scores.py`

### Implementation for User Story 1

- [x] T013 [US1] Map query rows to ranked entries (`rank`, `name`, `moves`, `time_seconds`, `created_at`) in `backend/services/leaderboard.py`
- [x] T014 [US1] Return HTTP 200 payload `{ "scores": [...] }` from `GET /api/scores` in `backend/api/scores.py`
- [x] T015 [US1] Ensure endpoint returns no more than 10 results in `backend/api/scores.py`

**Checkpoint**: Top-10 sorted leaderboard API works and is independently testable.

---

## Phase 4: User Story 2 - Show Empty Leaderboard State (Priority: P2)

**Goal**: Handle no-data conditions with stable API and UI empty states.

**Independent Test**: Empty table returns `scores: []`; frontend shows "no scores yet" state.

### Tests for User Story 2 (REQUIRED)

- [x] T016 [P] [US2] Add unit test for empty leaderboard query returning empty list in `tests/unit/test_leaderboard.py`
- [x] T017 [P] [US2] Add contract test for empty-table endpoint response (`200` + `scores: []`) in `tests/contract/test_get_scores.py`
- [x] T018 [P] [US2] Add UI route test asserting leaderboard empty-state marker exists in `tests/ui/test_index_route.py`

### Implementation for User Story 2

- [x] T019 [US2] Ensure read service returns empty list for no rows in `backend/services/leaderboard.py`
- [x] T020 [US2] Add frontend leaderboard empty-state container/message in `backend/templates/index.html`
- [x] T021 [US2] Add frontend rendering logic to show empty-state when `scores.length === 0` in `backend/templates/index.html`

**Checkpoint**: Empty-state is handled cleanly by backend and frontend.

---

## Phase 5: User Story 3 - View Leaderboard Screen After Win (Priority: P3)

**Goal**: After winning, user can open leaderboard screen and view styled top-10 table.

**Independent Test**: Win screen offers leaderboard action, fetches `GET /api/scores`, and renders table rows or error message.

### Tests for User Story 3 (REQUIRED)

- [x] T022 [P] [US3] Add UI route test for leaderboard screen container markup in `tests/ui/test_index_route.py`
- [x] T023 [P] [US3] Add UI route test for leaderboard table column headers marker in `tests/ui/test_index_route.py`
- [x] T024 [P] [US3] Add UI route test for `fetch('/api/scores')` usage marker in `tests/ui/test_index_route.py`
- [x] T025 [P] [US3] Add contract test for read-failure path returning `500` with `error` in `tests/contract/test_get_scores.py`

### Implementation for User Story 3

- [x] T026 [US3] Add "View Leaderboard" control on win screen in `backend/templates/index.html`
- [x] T027 [US3] Add leaderboard screen markup (styled table + close/back controls) in `backend/templates/index.html`
- [x] T028 [US3] Add JS function to fetch and render leaderboard rows after win in `backend/templates/index.html`
- [x] T029 [US3] Add JS function to toggle between win screen and leaderboard screen in `backend/templates/index.html`
- [x] T030 [US3] Add frontend error-state rendering when leaderboard fetch fails in `backend/templates/index.html`

**Checkpoint**: Win flow now includes functional leaderboard screen with table/empty/error states.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final consistency checks, docs, and full regression test pass.

- [x] T031 [P] Add concise `GET /api/scores` usage note in `README.md`
- [x] T032 [P] Validate/refresh feature quickstart commands in `specs/005-view-leaderboard-scores/quickstart.md`
- [x] T033 [P] Add lightweight CSS polish for leaderboard table readability in `backend/templates/index.html`
- [x] T034 Run focused leaderboard tests: `uv run pytest tests/unit/test_leaderboard.py tests/contract/test_get_scores.py tests/ui/test_index_route.py`
- [x] T035 Run full suite: `uv run pytest`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Start immediately.
- **Foundational (Phase 2)**: Depends on setup and blocks story phases.
- **User Stories (Phases 3-5)**: Depend on foundational completion.
- **Polish (Phase 6)**: Depends on all targeted stories complete.

### User Story Dependencies

- **US1 (P1)**: First deliverable; required by all later stories.
- **US2 (P2)**: Builds on US1 response contract.
- **US3 (P3)**: Depends on US1 endpoint + US2 empty-state behavior for complete UX.

### Within Each User Story

- Write tests first and confirm they fail.
- Implement service/endpoint/template changes.
- Re-run scoped tests.
- Close story only after checkpoint passes.

### Parallel Opportunities

- `T001` to `T003` can run in parallel.
- `T008` to `T012` can run in parallel.
- `T016` to `T018` can run in parallel.
- `T022` to `T025` can run in parallel.
- `T031` to `T033` can run in parallel.

---

## Parallel Example: User Story 1

```bash
# Parallel API test creation
Task: T010 tests/contract/test_get_scores.py
Task: T011 tests/contract/test_get_scores.py
Task: T012 tests/contract/test_get_scores.py

# Parallel service tests
Task: T008 tests/unit/test_leaderboard.py
Task: T009 tests/unit/test_leaderboard.py
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 and Phase 2.
2. Deliver Phase 3 (US1).
3. Validate sorted/ranked top-10 API behavior.

### Incremental Delivery

1. Add US1 ranked top-10 API.
2. Add US2 empty-state handling.
3. Add US3 frontend leaderboard screen integration.
4. Finish with polish and full regression tests.

### Parallel Team Strategy

1. Developer A: `backend/services/leaderboard.py`
2. Developer B: `backend/api/scores.py`
3. Developer C: `tests/contract/test_get_scores.py` and `tests/ui/test_index_route.py`
4. Developer D: `backend/templates/index.html`

---

## Notes

- Keep read-query logic in `backend/services/leaderboard.py` (same module as score writes).
- Preserve existing `POST /api/scores` behavior.
- Preserve existing game board flow while adding leaderboard view after win.
- Do not introduce authentication or non-required dependencies.
