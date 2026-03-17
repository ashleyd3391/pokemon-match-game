# Data Model: Game Board UI Served by Flask

## Server-Side Entities

### None

This feature introduces no new server-side data models. Game state is entirely
client-side (JavaScript). No SQLite reads or writes occur for this feature.
The existing `GameCard` and `NewGamePayload` entities from
`specs/002-random-pokemon-endpoint/data-model.md` are consumed by the frontend
as the result of `GET /api/game/new`.

---

## Client-Side Entities (JavaScript, in-memory only)

These are JavaScript objects that live in the browser for the duration of one
game session. They are not persisted and are destroyed when the page is closed
or the player clicks "Play Again".

### Entity: CardData

Purpose: Represents one card loaded from the API response.

Fields:
- `name` (string): Pokemon display name — used for match comparison.
- `sprite_url` (string): Absolute URL to the Pokemon sprite image — set as the
  `src` of an `<img>` element inside the card.
- `id` (number): Zero-based index in the original `cards` array — used as a
  unique DOM key to disambiguate the two cards of the same pair.

Validation Rules:
- `name` must be a non-empty string (validated on receipt from the API).
- `sprite_url` must be a non-empty string (validated on receipt from the API).

---

### Entity: CardElement

Purpose: Tracks the live DOM state of one card.

Fields:
- `element` (HTMLElement): Reference to the card's `<div>` in the DOM.
- `data` (CardData): The underlying data object.
- `flipped` (boolean): Whether the card is currently face-up (transitioning or
  fully flipped). Default: `false`.
- `matched` (boolean): Whether the card has been permanently matched.
  Default: `false`.

State Transitions:
```
face-down (flipped=false, matched=false)
    → [click] →
flipped (flipped=true, matched=false)
    → [match found] → matched (flipped=true, matched=true)  [terminal]
    → [no match, after delay] → face-down (flipped=false, matched=false)
```

---

### Entity: GameState

Purpose: Top-level singleton tracking the current session's progress.

Fields:
- `cards` (CardElement[]): All 16 card elements for the current board.
- `flippedCards` (CardElement[]): Cards currently face-up awaiting resolution.
  Length is 0, 1, or 2.
- `moves` (number): Count of completed pair attempts (increments when the
  second card of a pair attempt is clicked). Default: `0`.
- `matchedCount` (number): Count of matched pairs so far. Default: `0`.
  Game is won when `matchedCount === 8`.
- `timerInterval` (number | null): The return value of `setInterval` for the
  elapsed-time ticker, or `null` if the timer has not started or has been
  cleared.
- `startTime` (number | null): `Date.now()` value recorded when the first card
  is flipped. `null` before first flip and after game reset.
- `elapsedSeconds` (number): Seconds since `startTime`, updated every tick.
  Default: `0`.

Invariants:
- `flippedCards.length` is always 0, 1, or 2.
- When `flippedCards.length === 2` no new card clicks are processed.
- When `matchedCount === 8` the win overlay is shown and `timerInterval` is
  cleared.

---

## DOM Structure (informational)

```
#app
├── #hud                        ← heads-up display bar
│   ├── #move-counter           ← "Moves: N"
│   └── #timer-display          ← "Time: Ns"
├── #game-board                 ← CSS Grid, 4 columns × 4 rows
│   └── .card × 16             ← one per CardElement
│       ├── .card-inner         ← rotates on flip
│       │   ├── .card-front     ← Pokemon sprite face-up side
│       │   │   └── img.sprite  ← src = sprite_url
│       │   └── .card-back      ← face-down side (solid colour / pattern)
│       └── [data-name]         ← attribute used for match comparison
└── #win-overlay                ← hidden until all pairs matched
    ├── #win-moves              ← "You matched all in N moves"
    ├── #win-time               ← "Time: Ns"
    └── #play-again-btn         ← triggers client-side reset
```
