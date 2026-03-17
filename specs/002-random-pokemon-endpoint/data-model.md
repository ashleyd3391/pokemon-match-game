# Data Model: Random Pokemon Game Setup Endpoint

## Entity: PokemonSeed

Purpose: One unique Pokemon candidate used to create a pair.

Fields:
- `name` (str): Pokemon display name.
- `sprite_url` (str): Sprite URL from PokeAPI.

Validation Rules:
- `name` must be non-empty.
- `sprite_url` must be non-empty.
- Seed names must be unique in one response.

## Entity: GameCard

Purpose: One card entry in the endpoint response.

Fields:
- `name` (str): Pokemon display name.
- `sprite_url` (str): Pokemon sprite URL.

Validation Rules:
- Response contains exactly 16 cards.
- Exactly 8 unique names exist.
- Each unique name appears exactly twice.

## Entity: NewGamePayload

Purpose: Top-level API response shape.

Fields:
- `cards` (list[GameCard]): Shuffled paired cards.

Validation Rules:
- `cards` is present in successful response.
- `cards` list length is 16.
