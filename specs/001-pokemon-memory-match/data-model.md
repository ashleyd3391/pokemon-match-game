# Data Model: Pokemon Memory Match

## Entity: PokemonCardSeed

Purpose: Temporary data used to build paired memory cards from PokeAPI.

Fields:
- `pokemon_id` (int): Unique Pokemon identifier from PokeAPI.
- `name` (str): Pokemon name.
- `sprite_url` (str): URL for the default sprite image.

Validation Rules:
- `pokemon_id` must be positive.
- `sprite_url` must be non-empty.
- One game board must use unique `pokemon_id` values before pairing.

## Entity: MemoryCard

Purpose: Represents one card rendered on the game board for a session response.

Fields:
- `card_id` (str): Unique card id in response payload.
- `pokemon_id` (int): Source Pokemon id.
- `sprite_url` (str): Sprite displayed when face up.
- `position` (int): Index in shuffled board.

Validation Rules:
- Card list size must be even.
- Each `pokemon_id` appears exactly twice in a board response.
- `position` values are unique per board.

## Entity: GameResult

Purpose: Captures completed game metrics before persistence.

Fields:
- `player_name` (str): Display name entered by player.
- `moves` (int): Number of turn attempts.
- `elapsed_seconds` (int): Completion time in seconds.
- `score` (int): Calculated final score.

Validation Rules:
- `player_name` length 1..30 after trim.
- `moves` >= 1.
- `elapsed_seconds` >= 0.
- `score` >= 0.

## Entity: LeaderboardEntry

Purpose: Persisted score record in SQLite leaderboard table.

Fields:
- `id` (int, PK, auto increment)
- `player_name` (text)
- `moves` (integer)
- `elapsed_seconds` (integer)
- `score` (integer)
- `created_at` (text ISO-8601 UTC)

Indexes:
- Index on `score DESC, elapsed_seconds ASC, moves ASC` for efficient top-score retrieval.

State Transitions:
1. Game in progress (client state).
2. Game completed (client computes completed metrics).
3. Result submitted via API.
4. Leaderboard entry inserted and returned.
