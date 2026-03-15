# Research: Random Pokemon Game Setup Endpoint

## Decision 1: HTTP Client For PokeAPI

- Decision: Use `requests` to fetch Pokemon data from PokeAPI.
- Rationale: Explicit user requirement and minimal dependency footprint.
- Alternatives considered:
  - `httpx`: rejected because not required for this scope.
  - Flask internal HTTP helpers: rejected because they do not replace external HTTP client behavior.

## Decision 2: Fetch Logic Module Location

- Decision: Put all Pokemon fetch and validation logic in `backend/services/pokemon.py`.
- Rationale: Matches required separation and makes logic directly unit-testable.
- Alternatives considered:
  - Inline fetch logic in route file: rejected due to poor separation of concerns.

## Decision 3: Endpoint Contract

- Decision: Expose `GET /api/game/new` that returns a JSON object containing a `cards` list where each card has `name` and `sprite_url`.
- Rationale: Minimal response contract that fulfills feature requirement.
- Alternatives considered:
  - Returning raw PokeAPI responses: rejected because payload includes unnecessary fields.

## Decision 4: Pairing And Shuffle Strategy

- Decision: Build 8 unique seeds, duplicate each once to form pairs, then shuffle using Python randomization.
- Rationale: Deterministic process to guarantee pair integrity while providing varied card ordering.
- Alternatives considered:
  - Generate random cards independently: rejected because it cannot guarantee exact pairs.

## Decision 5: Test Strategy

- Decision: Use pytest unit tests for `pokemon.py` and pytest endpoint tests for `GET /api/game/new`.
- Rationale: Covers requested fetch logic and endpoint behavior with minimal overhead.
- Alternatives considered:
  - Endpoint tests only: rejected because service-level edge cases become harder to isolate.
