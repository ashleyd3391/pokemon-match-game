# Feature Specification: Game Board UI Served by Flask

**Feature Branch**: `003-game-board-ui`  
**Created**: 2026-03-15  
**Status**: Draft  
**Input**: User description: "Feature 2: Game board UI served by Flask. Create a Flask route GET / that serves a single HTML/CSS/JS file as the game frontend. The page fetches Pokemon card pairs from GET /api/game/new on load and renders a grid of face-down cards. The user clicks a card to flip it and reveal the Pokemon sprite. Two cards can be flipped at a time — if they match they stay face up, if not they flip back face down after a short delay. A move counter increments every time the user flips two cards. A timer starts when the first card is flipped. The game ends when all pairs are matched and shows a win screen with the player's final move count and time. Include pytest tests for the Flask route."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Serve the Game Board Page (Priority: P1)

As a player, I want to navigate to the root URL `/` in a browser so I can
load the Pokemon Memory Match game.

**Why this priority**: The Flask route that serves the HTML file is the entry
point for every subsequent feature. Without it, nothing else is reachable.

**Independent Test**: Perform `GET /` and assert the response status is 200
with `Content-Type: text/html`.

**Acceptance Scenarios**:

1. **Given** the Flask app is running, **When** a browser navigates to `/`,
   **Then** the server responds with HTTP 200 and an HTML document.
2. **Given** the HTML response, **When** its content is inspected,
   **Then** it contains a `<head>` tag, `<body>` tag, and embedded `<style>`
   and `<script>` sections (no external CSS or JS file references).

---

### User Story 2 - Load and Render the Card Grid (Priority: P2)

As a player, I want the game page to automatically fetch Pokemon card data
and display a grid of face-down cards so I can start playing immediately
after the page loads.

**Why this priority**: The visual game board depends on the card data from
`GET /api/game/new`. Rendering the grid is the core deliverable of this
feature.

**Independent Test**: Open the page in a browser (or a headless check) and
confirm 16 card elements are rendered face-down in a grid after page load.

**Acceptance Scenarios**:

1. **Given** the page has loaded, **When** `GET /api/game/new` returns 16
   cards, **Then** 16 card elements are rendered in a grid layout, all in
   the face-down state showing the card back.
2. **Given** the page is inspected before any card is clicked, **Then** no
   Pokemon sprite images are visible (cards are face-down).
3. **Given** `GET /api/game/new` fails with a non-2xx response,
   **Then** an error message is shown to the player.

---

### User Story 3 - Flip a Card to Reveal a Sprite (Priority: P3)

As a player, I want to click a face-down card to flip it and see the
Pokemon sprite underneath so I can begin memorizing positions.

**Why this priority**: Card flipping is the central interactive mechanic.
Without it the game cannot be played.

**Independent Test**: Simulate a card click in JavaScript, verify the card
transitions to a face-up state and the Pokemon sprite `<img>` becomes
visible.

**Acceptance Scenarios**:

1. **Given** a face-down card, **When** the player clicks it,
   **Then** the card flips to face-up and its Pokemon sprite is displayed.
2. **Given** a face-up card that has been flipped but not yet matched,
   **When** the player clicks it, **Then** the click has no effect
   (the card cannot be "un-flipped" manually).
3. **Given** a matched card, **When** the player clicks it,
   **Then** the click has no effect.

---

### User Story 4 - Two-Card Flip and Match Detection (Priority: P4)

As a player, I want to flip two cards at a time and have the game
automatically determine whether they match, so I make progress toward
completing the board.

**Why this priority**: This is the core game rule that drives all win
condition logic.

**Independent Test**: Simulate flipping two matching cards and verify they
remain face-up; simulate two non-matching cards and verify they flip back
after a short delay.

**Acceptance Scenarios**:

1. **Given** one card is face-up, **When** the player clicks a second card
   with the same Pokemon, **Then** both cards are marked matched and remain
   face-up permanently; no further clicks on those cards are registered.
2. **Given** one card is face-up, **When** the player clicks a second card
   with a different Pokemon, **Then** both cards are briefly shown face-up
   and then flip back to face-down after approximately 1 second.
3. **Given** two cards are already face-up and awaiting match resolution,
   **When** the player clicks a third card, **Then** the click is ignored
   until the pair is resolved.

---

### User Story 5 - Move Counter and Timer (Priority: P5)

As a player, I want to see how many moves I have made and how long I have
been playing so I can challenge myself to improve.

**Why this priority**: These metrics add replay value and are required by
the win screen (User Story 6), but they do not block core gameplay.

**Independent Test**: Simulate two card flips (one move), assert the move
counter DOM element shows `1`. Simulate first card flip, assert timer has
started and the display is updating.

**Acceptance Scenarios**:

1. **Given** the game has loaded and no cards have been flipped,
   **When** the move counter is read, **Then** it displays `0`.
2. **Given** the player flips two cards (one pair attempt),
   **When** the second card is flipped, **Then** the move counter
   increments by 1 (regardless of whether the pair matches).
3. **Given** no cards have been flipped, **When** the page is idle,
   **Then** the timer displays `0s` (or equivalent zero-time value).
4. **Given** the first card has been flipped, **When** time passes,
   **Then** the timer display updates to reflect elapsed seconds.

---

### User Story 6 - Win Screen (Priority: P6)

As a player, I want to see a congratulatory win screen when I have matched
all pairs, displaying my total move count and elapsed time, so I know the
game is complete.

**Why this priority**: Win detection and the results display complete the
full game loop. It requires all previous stories to be working.

**Independent Test**: Simulate all 8 pairs being matched, then assert a
win screen element is visible and contains the player's final move count
and elapsed time.

**Acceptance Scenarios**:

1. **Given** 7 pairs are matched and one pair remains, **When** the player
   matches the final pair, **Then** the win screen appears.
2. **Given** the win screen, **When** it is inspected,
   **Then** it displays the total number of moves taken and the elapsed
   game time.
3. **Given** the win screen is displayed, **When** the player interacts
   with a "Play Again" control, **Then** the game resets: `GET /api/game/new`
   is called again, the board re-renders, the move counter resets to `0`,
   and the timer resets.

---

### Edge Cases

- What happens when `GET /api/game/new` returns fewer than 16 cards?
  The page displays an error message instead of a broken board.
- What happens if the player double-clicks a card very quickly?
  The second click is ignored — only one card flip event is processed per
  card while that card's transition is in progress.
- What happens if the network request fails entirely (fetch error)?
  The page displays a human-readable error message with a retry option.
- What happens when the first pair attempt reveals two identical Pokemon
  at indices far apart in the grid? They match and both remain face-up.
- What is the timer resolution? Seconds (integer), updated every second.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The Flask application MUST expose a `GET /` route that returns
  the HTML game page with HTTP 200.
- **FR-002**: The HTML page MUST contain all CSS and JavaScript embedded
  directly — no separate static CSS or JS files are served.
- **FR-003**: On page load, the frontend MUST call `GET /api/game/new` and
  use the returned `cards` array to render 16 card elements in a grid.
- **FR-004**: Each card element MUST begin in a face-down state; clicking it
  MUST flip it to face-up and reveal the Pokemon sprite using the card's
  `sprite_url`.
- **FR-005**: At most two cards MUST be in the flipped-but-unresolved state
  simultaneously; additional click events MUST be suppressed while a pair
  is being evaluated.
- **FR-006**: When two flipped cards share the same `name`, they MUST be
  permanently marked matched (face-up, non-clickable).
- **FR-007**: When two flipped cards have different `name` values, they MUST
  flip back to face-down after a delay of approximately 1 second (800 ms to
  1200 ms).
- **FR-008**: A move counter MUST increment by 1 each time the player
  completes a pair attempt (i.e., flips a second card).
- **FR-009**: A timer MUST start counting elapsed seconds when the player
  clicks the first card for the first time, and MUST stop when the game is
  won.
- **FR-010**: When all 8 pairs are matched, the game MUST display a win
  screen showing the final move count and elapsed time.
- **FR-011**: The win screen MUST provide a "Play Again" option that resets
  the board completely without a full page reload.
- **FR-012**: If `GET /api/game/new` fails, the page MUST display a
  human-readable error message.

### Technical Constraints *(mandatory)*

- **TC-001**: Implementation MUST use Python with `uv` for dependency
  management and execution.
- **TC-002**: Backend MUST use Flask.
- **TC-003**: Frontend MUST be a single HTML file with embedded CSS/JS
  served by Flask — it MUST NOT be served as a static file via Flask's
  `send_from_directory` with a separate `frontend/` folder split; all HTML,
  CSS, and JS MUST be in one template or string returned by the Flask route.
- **TC-004**: Persistent data MUST use SQLite (no session data to persist
  for this feature; game state lives client-side only).
- **TC-005**: Pokemon data MUST be fetched from `https://pokeapi.co` via the
  existing `GET /api/game/new` endpoint — the frontend MUST NOT call
  PokéAPI directly.
- **TC-006**: Authentication MUST NOT be implemented.
- **TC-007**: Every feature MUST include corresponding pytest tests — at
  minimum: (a) `GET /` returns 200 with HTML content, (b) `GET /` response
  body contains expected structural markers (embedded script/style).

### Key Entities *(include if feature involves data)*

- **Card (client-side)**: Ephemeral JS object with `name` (string),
  `sprite_url` (string), `flipped` (bool), `matched` (bool), and a DOM
  reference. Lives in browser memory only; not persisted.
- **GameState (client-side)**: Object tracking `moves` (int), `startTime`
  (timestamp or null), `flippedCards` (array of 0–2 active cards),
  `matchedCount` (int). Lives in browser memory only.

## Success Criteria *(mandatory)*

### Measurable Outcomes

1. `GET /` returns HTTP 200 with `Content-Type: text/html` — verified by pytest.
2. The HTML response body contains `<script` and `<style` markers — verified
   by pytest.
3. All pytest tests introduced by this feature pass with `uv run pytest`.
4. A human can open `http://localhost:5000/`, see 16 face-down cards, flip
   pairs, watch the move counter increment, and see the win screen after
   matching all 8 pairs — verified manually.
5. Card pairs that do not match flip back face-down after approximately 1
   second without requiring any page reload.
6. The win screen displays a non-zero move count and a non-zero elapsed time
   after a full game is played.
