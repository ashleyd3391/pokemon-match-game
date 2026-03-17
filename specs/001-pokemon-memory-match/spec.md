# Feature Specification: Pokemon Memory Match

**Feature Branch**: `001-pokemon-memory-match`  
**Created**: 2026-03-15  
**Status**: Draft  
**Input**: User description: "Build a Pokemon Memory Match game. The user is shown a grid of face-down cards. Each card has a Pokemon sprite on the back. Cards come in pairs. The user clicks two cards to flip them - if they match, they stay face up. If not, they flip back. The game ends when all pairs are matched. The user's score based on moves and time is saved to a leaderboard. The user can view the top scores on a leaderboard screen. Pokemon are fetched randomly from PokeAPI so every game is different."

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

### User Story 1 - Play And Complete A Match Game (Priority: P1)

As a player, I want to flip cards and find matching Pokemon pairs so I can
complete the game.

**Why this priority**: Core gameplay is the primary value. Without matching and
completion logic, the feature is not usable.

**Independent Test**: Start a game, flip cards, verify matching pairs stay face
up, verify non-matching pairs flip back, and verify the game ends only when all
pairs are matched.

**Acceptance Scenarios**:

1. **Given** a new game board with all cards face down, **When** the user clicks
  one card, **Then** that card is shown face up.
2. **Given** one face-up card, **When** the user clicks a second card with the
  same Pokemon, **Then** both cards remain face up and are marked matched.
3. **Given** one face-up card, **When** the user clicks a second card with a
  different Pokemon, **Then** both cards briefly show and then return face down.
4. **Given** all pairs have been matched, **When** the final match is made,
  **Then** the game is marked complete and final score data is produced.

---

### User Story 2 - Save Score To Leaderboard (Priority: P2)

As a player, I want my completed game score saved so I can compare results.

**Why this priority**: Score persistence gives replay motivation and enables a
meaningful leaderboard.

**Independent Test**: Complete a game, submit a player name, and verify a new
leaderboard entry is stored with moves, elapsed time, and computed score.

**Acceptance Scenarios**:

1. **Given** a completed game with score data, **When** the player submits a
  valid name, **Then** the system saves the leaderboard entry.
2. **Given** a leaderboard with existing entries, **When** a new entry is saved,
  **Then** it appears in ranking order by best score.

---

### User Story 3 - View Leaderboard (Priority: P3)

As a player, I want to view top scores on a leaderboard screen so I can track
high-performing games.

**Why this priority**: Viewing top scores supports competitiveness but depends
on score saving from User Story 2.

**Independent Test**: Open leaderboard screen and verify top ranked entries are
displayed with player name, moves, elapsed time, score, and completion date.

**Acceptance Scenarios**:

1. **Given** saved leaderboard data, **When** the user opens the leaderboard,
   **Then** the top scores are shown in descending score order.
2. **Given** no leaderboard entries, **When** the user opens the leaderboard,
   **Then** the UI shows a clear empty-state message.

---

### Edge Cases

- If PokeAPI request fails before board creation, the system shows a recoverable
  error and allows retrying game setup.
- If PokeAPI returns duplicate Pokemon in a selection batch, duplicates are
  removed and replaced so each pair maps to a distinct Pokemon.
- While two unmatched cards are in temporary reveal state, additional card
  clicks are ignored.
- If the player submits an empty or whitespace-only name, score submission is
  rejected with clear validation feedback.
- If elapsed time is zero or extremely low due to abnormal client timing,
  scoring calculation still returns a bounded, non-negative score.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST start a new game by fetching a random set of Pokemon
  from PokeAPI and creating a shuffled card grid containing exactly two cards
  per selected Pokemon.
- **FR-002**: System MUST show all cards face down at game start and allow
  flipping cards via click interaction.
- **FR-003**: System MUST enforce two-card turn logic where only two unmatched
  cards can be face up at once before match evaluation.
- **FR-004**: System MUST keep matched pairs face up for the remainder of the
  game and return non-matching pairs to face-down state after a short delay.
- **FR-005**: System MUST track move count and elapsed time from first card flip
  until game completion.
- **FR-006**: System MUST compute final score at game completion using both move
  count and elapsed time.
- **FR-007**: Users MUST be able to submit a player name after completing a game
  to save their result to the leaderboard.
- **FR-008**: System MUST persist leaderboard entries with at least player name,
  score, moves, elapsed time, and completion timestamp.
- **FR-009**: Users MUST be able to open a leaderboard screen and view top
  ranked entries.
- **FR-010**: System MUST support starting a new game that re-fetches random
  Pokemon so game content can differ between sessions.

### Technical Constraints *(mandatory)*

- **TC-001**: Implementation MUST use Python with `uv` for dependency management and execution.
- **TC-002**: Backend MUST use Flask.
- **TC-003**: Frontend MUST be a single HTML file with embedded CSS/JS served by Flask.
- **TC-004**: Persistent data MUST use SQLite.
- **TC-005**: Pokemon data MUST be fetched from `https://pokeapi.co`.
- **TC-006**: Authentication MUST NOT be implemented unless explicitly requested by a constitution amendment.
- **TC-007**: Every feature MUST include corresponding pytest tests.

### Key Entities *(include if feature involves data)*

- **GameSession**: Represents one active playthrough. Key attributes include
  session id, start time, end time, move count, elapsed seconds, status, and
  final score.
- **MemoryCard**: Represents a board card. Key attributes include card id,
  session id, Pokemon id, sprite url, position index, and matched state.
- **LeaderboardEntry**: Represents one saved finished-game result. Key
  attributes include entry id, player name, score, moves, elapsed seconds, and
  created timestamp.
- **PokemonOption**: Represents fetched Pokemon metadata used to build pairs.
  Key attributes include Pokemon id, name, and sprite url.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of completed games correctly end only when all pairs are
  matched.
- **SC-002**: 100% of tested non-matching turns return cards to face-down state
  after evaluation.
- **SC-003**: 100% of completed games produce a saved leaderboard entry when a
  valid player name is submitted.
- **SC-004**: Leaderboard screen displays at most the top 10 scores in correct
  rank order by score.
- **SC-005**: In at least 80% of consecutive new-game starts in test runs,
  selected Pokemon sets differ from the previous game.
