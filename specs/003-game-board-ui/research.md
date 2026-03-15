# Research: Game Board UI Served by Flask

## Decision 1: HTML Delivery Mechanism — `render_template` vs. Inline String

- **Decision**: Use Flask's `render_template("index.html")` with the template
  stored at `backend/templates/index.html`.
- **Rationale**: `render_template` is the idiomatic Flask way to serve HTML. It
  keeps the route handler a one-liner and makes the HTML authoring experience
  natural (syntax highlighting, no triple-quoted escaping). The template is a
  single file with all CSS and JS embedded, so the "single HTML file"
  constraint is fully satisfied.
- **Alternatives considered**:
  - Returning a raw multi-line Python string from the route: rejected because
    triple-quoted HTML strings inside Python are difficult to edit, have no
    syntax highlighting, and require escaping `{` / `}` for Jinja-like syntax.
  - Serving `index.html` as a static file via `send_from_directory`: rejected
    because that would require a separate `frontend/` directory and would not
    go through Flask route registration, making pytest route tests harder to
    write.

## Decision 2: Blueprint Layout for the New Route

- **Decision**: Create `backend/api/index.py` with an `index_blueprint`
  registered at prefix `""` (root), exposing `GET /`.
- **Rationale**: Mirrors the existing `game_blueprint` pattern already in the
  project. Keeps `app.py` as a thin factory; each route concern lives in its
  own module.
- **Alternatives considered**:
  - Adding `GET /` directly to `app.py`: rejected because it bypasses the
    blueprint pattern already established by `game.py`.

## Decision 3: Game State Location — Client-Side Only

- **Decision**: All game state (`flippedCards`, `moves`, `startTime`,
  `matchedCount`) lives in JavaScript variables scoped to the page. No
  server-side session, no SQLite writes for this feature.
- **Rationale**: The constitution requires SQLite for persistent data; game
  state between card flips is ephemeral and browser-local by nature. A single
  player game session does not need to survive a page refresh.
- **Alternatives considered**:
  - Server-side session via Flask's `session` object: rejected because it adds
    complexity and is not required for the stated feature scope.

## Decision 4: CSS Layout Strategy — CSS Grid

- **Decision**: Use CSS Grid to render the 16-card board (4 columns × 4 rows).
- **Rationale**: CSS Grid is natively supported in all modern browsers without a
  framework. A 4×4 grid matches the 16-card (8-pair) board and is responsive
  with a single `grid-template-columns: repeat(4, 1fr)` declaration.
- **Alternatives considered**:
  - Flexbox: rejected because a fixed two-dimensional grid is semantically
    clearer with Grid.
  - CSS framework (Bootstrap, Tailwind): rejected because the constitution
    prohibits a separate frontend build toolchain and adding a CDN link would
    be an external dependency.

## Decision 5: Card Flip Animation — CSS 3D Transform

- **Decision**: Implement card flip using a CSS `perspective` + `rotateY`
  3D transform toggled by a JavaScript class addition.
- **Rationale**: Pure CSS transitions are smooth, require no animation library,
  and do not add any bytes beyond what is already in the HTML. The `.flipped`
  class on the card element is the single source of truth for visual state.
- **Alternatives considered**:
  - JS `setTimeout` cross-fade: rejected because 3D CSS transforms are more
    visually appropriate for a card-flip metaphor.

## Decision 6: Match-Resolution Delay

- **Decision**: Use `setTimeout(resolve, 1000)` (1000 ms) to flip non-matching
  cards back after the player has had time to see both sprites.
- **Rationale**: 1 second is a widely-used convention in memory-match games and
  matches the 800–1200 ms window specified in FR-007.
- **Alternatives considered**:
  - Immediately flip back: rejected because players need time to register which
    Pokemon they saw.
  - Configurable delay via a server option: rejected as over-engineering for
    this scope.

## Decision 7: Test Scope — Route-Level pytest Only

- **Decision**: Write pytest tests that call `GET /` on the Flask test client
  and assert (a) HTTP 200, (b) `Content-Type: text/html`, and (c) key HTML
  structural markers (`<script`, `<style`, `id="game-board"`) are present in
  the response body. No browser-automation tests (Playwright/Selenium).
- **Rationale**: The constitution requires at least one passing pytest test per
  feature. Browser automation is a separate dependency not permitted by the
  "no extra packages" constraint for this feature scope. The JS game logic is
  validated manually per FR-004–FR-012.
- **Alternatives considered**:
  - Playwright end-to-end tests: rejected because they require an additional
    package and a running browser binary, violating the minimal-dependency
    constraint.

## Decision 8: Timer Implementation

- **Decision**: Use `setInterval` (1-second tick) started on the first card
  click. Stop the interval on win. Display elapsed seconds as an integer.
- **Rationale**: `setInterval` is the simplest native approach; no library
  needed. Integer seconds are sufficient precision for a casual game.
- **Alternatives considered**:
  - `requestAnimationFrame`-based timer: rejected as unnecessarily complex for
    displaying whole-second counts.

## Decision 9: Play Again Behaviour

- **Decision**: The "Play Again" button resets all JS state variables, clears
  the `#game-board` element, hides the win overlay, and calls
  `GET /api/game/new` again — no page reload.
- **Rationale**: A client-side reset avoids a round-trip HTML re-render and
  gives a snappier feel. All state is already in JS variables so resetting them
  is trivial.
- **Alternatives considered**:
  - Full page reload (`window.location.reload()`): rejected because it is
    slower and visually jarring compared to an in-place reset.
