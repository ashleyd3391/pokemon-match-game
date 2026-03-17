# Tasks: Random Pokemon Game Setup Endpoint

**Input**: Design documents from `/specs/002-random-pokemon-endpoint/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are REQUIRED. Every feature MUST include corresponding pytest tasks and passing coverage.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize minimal Flask + uv + pytest scaffolding for this endpoint feature.

- [x] T001 Create backend and tests directories per plan in `backend/` and `tests/`
- [x] T002 Initialize dependency metadata for uv in `pyproject.toml`
- [x] T003 [P] Add Flask app entrypoint and app factory in `backend/app.py`
- [x] T004 [P] Add game API module scaffold in `backend/api/game.py`
- [x] T005 [P] Add pokemon service module scaffold in `backend/services/pokemon.py`
- [x] T006 [P] Add shared pytest fixtures for Flask test client in `tests/conftest.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Build reusable data-fetch and card-assembly logic before story-specific API behavior.

**CRITICAL**: No user story work starts before this phase is complete.

- [x] T007 Implement PokeAPI request helper using requests in `backend/services/pokemon.py`
- [x] T008 Implement validation for usable sprite_url in `backend/services/pokemon.py`
- [x] T009 Implement unique Pokemon sampling for 8 seeds in `backend/services/pokemon.py`
- [x] T010 Implement pair duplication logic (8 seeds -> 16 cards) in `backend/services/pokemon.py`
- [x] T011 Implement card shuffling utility in `backend/services/pokemon.py`
- [x] T012 Wire Flask route registration for game API in `backend/app.py`

**Checkpoint**: Foundational logic and routing are ready.

---

## Phase 3: User Story 1 - Get New Shuffled Card Set (Priority: P1) MVP

**Goal**: Return a valid 16-card shuffled payload with paired Pokemon cards.

**Independent Test**: `GET /api/game/new` returns 200 and payload with 16 cards, each card including `name` and `sprite_url`, with each name appearing exactly twice.

### Tests for User Story 1 (REQUIRED)

- [x] T013 [P] [US1] Add unit test for 8-seed uniqueness and 16-card output in `tests/unit/test_pokemon.py`
- [x] T014 [P] [US1] Add unit test for pair integrity (each name appears twice) in `tests/unit/test_pokemon.py`
- [x] T015 [P] [US1] Add contract test for successful endpoint payload shape in `tests/contract/test_get_game_new.py`
- [x] T016 [US1] Add endpoint test asserting card count and field presence in `tests/contract/test_get_game_new.py`

### Implementation for User Story 1

- [x] T017 [US1] Implement `GET /api/game/new` success path in `backend/api/game.py`
- [x] T018 [US1] Connect endpoint to pokemon service assembly function in `backend/api/game.py`
- [x] T019 [US1] Return normalized JSON payload `{ "cards": [...] }` in `backend/api/game.py`

**Checkpoint**: Core endpoint works and is independently testable.

---

## Phase 4: User Story 2 - Handle Upstream API Failures (Priority: P2)

**Goal**: Return recoverable structured error responses when upstream retrieval/assembly fails.

**Independent Test**: Simulated requests/PokeAPI failures produce 502 JSON with `error` field and no server crash.

### Tests for User Story 2 (REQUIRED)

- [x] T020 [P] [US2] Add unit test for upstream request failure handling in `tests/unit/test_pokemon.py`
- [x] T021 [P] [US2] Add unit test for missing sprite replacement/exhaustion behavior in `tests/unit/test_pokemon.py`
- [x] T022 [US2] Add contract test for 502 error response schema in `tests/contract/test_get_game_new.py`

### Implementation for User Story 2

- [x] T023 [US2] Add exception handling and error mapping in `backend/api/game.py`
- [x] T024 [US2] Add bounded retry/failure behavior in `backend/services/pokemon.py`
- [x] T025 [US2] Return structured error payload with clear message in `backend/api/game.py`

**Checkpoint**: Endpoint handles upstream failure scenarios safely.

---

## Phase 5: User Story 3 - Return Randomized Board Order (Priority: P3)

**Goal**: Ensure most consecutive requests produce different card order.

**Independent Test**: Repeated endpoint calls show non-identical order in most runs under test.

### Tests for User Story 3 (REQUIRED)

- [x] T026 [P] [US3] Add unit test for shuffle operation changing order in `tests/unit/test_pokemon.py`
- [x] T027 [US3] Add contract test comparing consecutive response order in `tests/contract/test_get_game_new.py`

### Implementation for User Story 3

- [x] T028 [US3] Finalize randomization strategy and deterministic test seams in `backend/services/pokemon.py`

**Checkpoint**: Randomized ordering behavior is verified.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and minimal documentation updates.

- [x] T029 [P] Update quickstart command/examples if needed in `specs/002-random-pokemon-endpoint/quickstart.md`
- [x] T030 [P] Add concise endpoint usage note in `README.md`
- [x] T031 Run full endpoint-feature test set via `uv run pytest tests/unit/test_pokemon.py tests/contract/test_get_game_new.py`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Starts immediately.
- **Foundational (Phase 2)**: Depends on Setup completion and blocks user stories.
- **User Stories (Phases 3-5)**: Depend on Foundational completion.
- **Polish (Phase 6)**: Depends on all targeted stories being complete.

### User Story Dependencies

- **US1 (P1)**: First deliverable, no dependency on later stories.
- **US2 (P2)**: Depends on US1 endpoint wiring.
- **US3 (P3)**: Depends on US1 successful payload behavior.

### Within Each User Story

- Write tests first and confirm they fail.
- Implement service logic before endpoint mapping where applicable.
- Re-run tests before closing each story checkpoint.

### Parallel Opportunities

- `T003` to `T006` can run in parallel.
- `T013` to `T015` can run in parallel.
- `T020` and `T021` can run in parallel.
- `T029` and `T030` can run in parallel.

---

## Parallel Example: User Story 1

```bash
# Parallel test creation
Task: T013 tests/unit/test_pokemon.py
Task: T015 tests/contract/test_get_game_new.py

# Parallel setup scaffolding
Task: T004 backend/api/game.py
Task: T005 backend/services/pokemon.py
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 and Phase 2.
2. Deliver Phase 3 (US1).
3. Validate payload shape, pair integrity, and 16-card output.

### Incremental Delivery

1. Add US1 success behavior.
2. Add US2 failure handling.
3. Add US3 randomization verification.
4. Run polish and final tests.

### Parallel Team Strategy

1. Developer A: `backend/services/pokemon.py`
2. Developer B: `backend/api/game.py`
3. Developer C: pytest files in `tests/unit/` and `tests/contract/`

---

## Notes

- Keep implementation minimal and scoped to this endpoint.
- Keep fetch logic in `backend/services/pokemon.py` as required.
- Do not add authentication or unrelated endpoints.

