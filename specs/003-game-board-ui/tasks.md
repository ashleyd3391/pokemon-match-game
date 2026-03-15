# Tasks: Game Board UI Served by Flask

**Input**: Design documents from `/specs/003-game-board-ui/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are REQUIRED. Every feature MUST include corresponding pytest tasks and passing coverage.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create the new source files and test directory needed for this feature.
No user story work starts before this phase.

- [x] T001 Create `backend/api/index.py` with an empty `index_blueprint` Blueprint
- [x] T002 Create `backend/templates/` directory and empty `backend/templates/index.html`
- [x] T003 [P] Create `tests/ui/` directory and empty `tests/ui/__init__.py`
- [x] T004 [P] Create `tests/ui/test_index_route.py` stub (imports only, no test functions yet)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Wire the new blueprint into the Flask app factory and verify the
app still starts cleanly. No user story implementation until this is green.

**CRITICAL**: No user story work starts before this phase is complete.

- [x] T005 Register `index_blueprint` from `backend/api/index.py` in `backend/app.py`
- [x] T006 Verify existing tests still pass after blueprint registration: `uv run pytest tests/unit/ tests/contract/`

**Checkpoint**: App factory registers both blueprints; all 10 existing tests pass.

---

## Phase 3: User Story 1 — Serve the Game Board Page (Priority: P1) MVP

**Goal**: `GET /` returns HTTP 200 with an HTML document that contains embedded
`<style>` and `<script>` blocks and the key DOM scaffold elements.

**Independent Test**: `GET /` via Flask test client returns 200, `text/html`
Content-Type, and response body contains `<script`, `<style`, and `id="game-board"`.

### Tests for User Story 1 (REQUIRED)

- [x] T007 [P] [US1] Add test asserting `GET /` returns HTTP 200 in `tests/ui/test_index_route.py`
- [x] T008 [P] [US1] Add test asserting `Content-Type` contains `text/html` in `tests/ui/test_index_route.py`
- [x] T009 [P] [US1] Add test asserting response body contains `<style` in `tests/ui/test_index_route.py`
- [x] T010 [P] [US1] Add test asserting response body contains `<script` in `tests/ui/test_index_route.py`
- [x] T011 [P] [US1] Add test asserting response body contains `id="game-board"` in `tests/ui/test_index_route.py`

### Implementation for User Story 1

- [x] T012 [US1] Implement `GET /` route in `backend/api/index.py` returning `render_template("index.html")`
- [x] T013 [US1] Write the HTML skeleton in `backend/templates/index.html` with:
  - `<!DOCTYPE html>`, `<html>`, `<head>`, `<body>` tags
  - One `<style>` block (CSS, may be empty placeholder at this stage)
  - One `<script>` block (JS, may be empty placeholder at this stage)
  - `<div id="app">` wrapping the full UI
  - `<div id="hud">` containing `<span id="move-counter">` and `<span id="timer-display">`
  - `<div id="game-board">` (the card grid container, initially empty)
  - `<div id="win-overlay" style="display:none">` with `<span id="win-moves">`, `<span id="win-time">`, and `<button id="play-again-btn">`
- [x] T014 [US1] Run US1 tests to confirm they pass: `uv run pytest tests/ui/test_index_route.py`

**Checkpoint**: `GET /` is live, structure tests pass, route is independently demonstrable.

---

## Phase 4: User Story 2 — Load and Render the Card Grid (Priority: P2)

**Goal**: On page load, the JS calls `GET /api/game/new`, receives the cards
array, and renders 16 `.card` elements inside `#game-board` in face-down state.
An error message is shown if the fetch fails.

**Independent Test**: Manually open `http://localhost:5000/` and confirm 16
face-down cards appear in a grid. No sprites visible before any click.

### Tests for User Story 2 (REQUIRED)

- [x] T015 [P] [US2] Add test asserting response body contains `fetch('/api/game/new'` (or equivalent JS fetch call) in `tests/ui/test_index_route.py`
- [x] T016 [P] [US2] Add test asserting response body contains `.card` CSS class definition or selector in `tests/ui/test_index_route.py`

### Implementation for User Story 2

- [x] T017 [US2] Add CSS Grid layout to `<style>` block in `backend/templates/index.html`:
  - `#game-board { display: grid; grid-template-columns: repeat(4, 1fr); gap: ...; }`
  - `.card`, `.card-inner`, `.card-front`, `.card-back` with CSS 3D perspective/transform rules
  - Face-down default: `.card-inner` not rotated; `.card-back` visible, `.card-front` hidden
- [x] T018 [US2] Add `loadGame()` function to `<script>` block in `backend/templates/index.html`:
  - Calls `fetch('/api/game/new')` on `DOMContentLoaded`
  - Validates response is ok and `cards` array has length 16; shows error message otherwise
  - Calls `renderBoard(cards)` on success
- [x] T019 [US2] Add `renderBoard(cards)` function in `<script>` block:
  - Clears `#game-board` innerHTML
  - Iterates over `cards`; creates one `.card` div per card with nested `.card-inner`, `.card-front img`, `.card-back` elements
  - Sets `data-name` attribute on each `.card` to card's `name`
  - Sets `img.src` to card's `sprite_url` (image hidden in face-down state by CSS)
  - Attaches `handleCardClick` click listener to each card
- [x] T020 [US2] Add error display helper `showError(message)` in `<script>` block:
  - Clears `#game-board` and renders an error `<p>` with the message and a "Retry" button that calls `loadGame()` again

**Checkpoint**: Page loads, 16 face-down cards render in grid, error path shows retry message.

---

## Phase 5: User Story 3 — Flip a Card to Reveal a Sprite (Priority: P3)

**Goal**: Clicking a face-down card applies the `.flipped` CSS class to reveal
the Pokemon sprite. Clicking an already-flipped or matched card does nothing.

**Independent Test**: Manually click one card; sprite becomes visible and card
animates to face-up. Clicking it again has no effect.

### Tests for User Story 3 (REQUIRED)

- [x] T021 [P] [US3] Add test asserting response body contains `.flipped` CSS class definition in `tests/ui/test_index_route.py`
- [x] T022 [P] [US3] Add test asserting response body contains `handleCardClick` function name in `tests/ui/test_index_route.py`

### Implementation for User Story 3

- [x] T023 [US3] Add `.flipped` CSS rule to `<style>` block in `backend/templates/index.html`:
  - `.card.flipped .card-inner { transform: rotateY(180deg); }`
  - Ensure `.card-front` is shown and `.card-back` is hidden when `.flipped` is present
  - Add `transition: transform 0.5s` on `.card-inner` for smooth animation
- [x] T024 [US3] Add `handleCardClick(event)` function in `<script>` block:
  - Returns immediately if `gameState.locked` is `true` (pair in-flight)
  - Returns immediately if clicked card has `matched` or `flipped` state in `gameState`
  - Adds `.flipped` class to the clicked card element
  - Updates the card's state in `gameState.cards`
  - Pushes card entry to `gameState.flippedCards`
  - Calls `checkForMatch()` when `gameState.flippedCards.length === 2`
- [x] T025 [US3] Initialize `gameState` object in `<script>` block:
  - `{ cards: [], flippedCards: [], moves: 0, matchedCount: 0, startTime: null, timerInterval: null, elapsedSeconds: 0, locked: false }`

**Checkpoint**: Single-card flip works; guard conditions prevent double-flip and matched-card clicks.

---

## Phase 6: User Story 4 — Two-Card Flip and Match Detection (Priority: P4)

**Goal**: After two cards are flipped, matching pairs stay face-up permanently;
non-matching pairs flip back after 1 000 ms. No third card can be clicked during evaluation.

**Independent Test**: Manually flip two matching cards — both stay face-up.
Flip two non-matching cards — both flip back after ~1 second. Try clicking a
third card while two are face-up — click is ignored.

### Tests for User Story 4 (REQUIRED)

- [x] T026 [P] [US4] Add test asserting response body contains `checkForMatch` function name in `tests/ui/test_index_route.py`
- [x] T027 [P] [US4] Add test asserting response body contains `setTimeout` (proves mismatch delay is present) in `tests/ui/test_index_route.py`

### Implementation for User Story 4

- [x] T028 [US4] Add `checkForMatch()` function in `<script>` block:
  - Sets `gameState.locked = true` to block further clicks
  - Reads `name` from both entries in `gameState.flippedCards`
  - **Match path**: marks both cards `matched = true`, adds `.matched` CSS class, increments `gameState.matchedCount`, clears `flippedCards`, sets `locked = false`, calls `incrementMoves()`, calls `checkWin()`
  - **No-match path**: calls `incrementMoves()`, then `setTimeout` (1 000 ms) that removes `.flipped` class from both cards, resets their `flipped` state in `gameState`, clears `flippedCards`, sets `locked = false`
- [x] T029 [US4] Add `.matched` CSS rule in `<style>` block to visually distinguish matched cards (e.g., reduced opacity, coloured border)

**Checkpoint**: Full match/no-match game loop works end-to-end from card click to resolution.

---

## Phase 7: User Story 5 — Move Counter and Timer (Priority: P5)

**Goal**: HUD displays live move count and elapsed seconds. Counter increments
per pair attempt; timer starts on first card click and stops on win.

**Independent Test**: Manually flip two cards; `#move-counter` text updates to
`Moves: 1`. Flip first card; `#timer-display` starts incrementing.

### Tests for User Story 5 (REQUIRED)

- [x] T030 [P] [US5] Add test asserting response body contains `id="move-counter"` in `tests/ui/test_index_route.py`
- [x] T031 [P] [US5] Add test asserting response body contains `id="timer-display"` in `tests/ui/test_index_route.py`
- [x] T032 [P] [US5] Add test asserting response body contains `setInterval` (proves timer tick is present) in `tests/ui/test_index_route.py`

### Implementation for User Story 5

- [x] T033 [US5] Add `startTimer()` function in `<script>` block:
  - Guards against re-starting if `gameState.startTime` is already set
  - Records `gameState.startTime = Date.now()`
  - Sets `gameState.timerInterval = setInterval(tickTimer, 1000)`
- [x] T034 [US5] Add `tickTimer()` function in `<script>` block:
  - Updates `gameState.elapsedSeconds = Math.floor((Date.now() - gameState.startTime) / 1000)`
  - Sets `document.getElementById('timer-display').textContent = 'Time: ' + gameState.elapsedSeconds + 's'`
- [x] T035 [US5] Add `incrementMoves()` function in `<script>` block:
  - Increments `gameState.moves`
  - Sets `document.getElementById('move-counter').textContent = 'Moves: ' + gameState.moves`
- [x] T036 [US5] Call `startTimer()` inside `handleCardClick` on the first card flip
  (guard: only call when `gameState.startTime === null`)

**Checkpoint**: HUD updates in real time; move counter and timer both work correctly.

---

## Phase 8: User Story 6 — Win Screen (Priority: P6)

**Goal**: When all 8 pairs are matched, the win overlay becomes visible showing
final move count and time. "Play Again" fully resets the game without a page reload.

**Independent Test**: Manually complete a full game; win overlay appears with
correct stats. Click "Play Again"; board resets, counter and timer return to zero.

### Tests for User Story 6 (REQUIRED)

- [x] T037 [P] [US6] Add test asserting response body contains `id="win-overlay"` in `tests/ui/test_index_route.py`
- [x] T038 [P] [US6] Add test asserting response body contains `id="play-again-btn"` in `tests/ui/test_index_route.py`
- [x] T039 [P] [US6] Add test asserting response body contains `checkWin` function name in `tests/ui/test_index_route.py`
- [x] T040 [P] [US6] Add test asserting response body contains `resetGame` function name in `tests/ui/test_index_route.py`

### Implementation for User Story 6

- [x] T041 [US6] Add `checkWin()` function in `<script>` block:
  - Returns early if `gameState.matchedCount < 8`
  - Clears `gameState.timerInterval` via `clearInterval`
  - Sets `#win-moves` text to final move count
  - Sets `#win-time` text to final elapsed seconds
  - Makes `#win-overlay` visible (`style.display = 'flex'` or similar)
- [x] T042 [US6] Add `resetGame()` function in `<script>` block:
  - Clears `gameState.timerInterval` if still running
  - Resets all `gameState` fields to initial values
  - Resets `#move-counter` and `#timer-display` text to zero values
  - Hides `#win-overlay`
  - Calls `loadGame()` to fetch a new card set and re-render the board
- [x] T043 [US6] Attach `resetGame` to `#play-again-btn` click event in `<script>` block
- [x] T044 [US6] Add CSS for `#win-overlay` in `<style>` block:
  - Centered overlay covering the board (`position: fixed`, `top: 0`, `left: 0`, `width: 100%`, `height: 100%`)
  - Flexbox column layout for message + button
  - Initially `display: none`

**Checkpoint**: Full game loop complete — play, win, reset, and replay all work.

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Final styling polish, HUD defaults, accessibility minimums, and
end-to-end test run.

- [x] T045 [P] Set initial HUD text in `backend/templates/index.html` on page load: `move-counter` → `Moves: 0`, `timer-display` → `Time: 0s`
- [x] T046 [P] Add `<title>Pokemon Memory Match</title>` and `<meta charset="utf-8">` to `<head>` in `backend/templates/index.html`
- [x] T047 [P] Add `alt` text to sprite `<img>` elements equal to the Pokemon `name` for accessibility
- [x] T048 [P] Update `specs/003-game-board-ui/quickstart.md` if any setup steps changed
- [x] T049 [P] Add one-line UI section to `README.md` noting `GET /` serves the game board
- [x] T050 Run full test suite: `uv run pytest`

---

## Dependencies & Execution Order

```
T001-T004 (setup)
    ↓
T005-T006 (foundational — blueprint wired, existing tests green)
    ↓
T007-T014 (US1 — route live, HTML skeleton, structure tests pass)
    ↓
T015-T020 (US2 — JS fetch + grid render)
    ↓
T021-T025 (US3 — card flip mechanics)
    ↓
T026-T029 (US4 — match detection, mismatch delay)
    ↓
T030-T036 (US5 — move counter + timer)
    ↓
T037-T044 (US6 — win screen + play again)
    ↓
T045-T050 (polish + full test run)
```

Parallelism: Within each phase, tasks marked `[P]` can be worked concurrently
because they touch different functions or test assertions with no shared state.
