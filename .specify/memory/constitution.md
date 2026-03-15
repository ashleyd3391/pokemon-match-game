<!--
Sync Impact Report
- Version change: N/A -> 1.0.0
- Modified principles:
  - Placeholder Principle 1 -> I. Python + uv Only
  - Placeholder Principle 2 -> II. Flask-Served Web App
  - Placeholder Principle 3 -> III. SQLite Persistence
  - Placeholder Principle 4 -> IV. PokéAPI as Pokemon Source
  - Placeholder Principle 5 -> V. Feature-Level Pytest Coverage
- Added sections:
  - Additional Constraints
  - Development Workflow
- Removed sections:
  - None
- Templates requiring updates:
  - updated: .specify/templates/plan-template.md
  - updated: .specify/templates/spec-template.md
  - updated: .specify/templates/tasks-template.md
  - pending: .specify/templates/commands/*.md (directory not present in this repo)
- Deferred TODOs:
  - None
-->

# Final Project Constitution

## Core Principles

### I. Python + uv Only
All application code MUST be Python. Dependency management, environment execution,
and lockfile workflows MUST use `uv` (for example `uv add`, `uv run`, and
`uv sync`). Mixing other Python dependency managers in project workflows is
not allowed.

Rationale: A single toolchain eliminates environment drift and keeps setup simple.

### II. Flask-Served Web App
The backend MUST use Flask. The frontend MUST be implemented as exactly one
HTML file with embedded CSS and JavaScript, and MUST be served by Flask routes.
No separate frontend build toolchain or multi-file SPA framework is permitted.

Rationale: The architecture stays easy to understand and quick to iterate on.

### III. SQLite Persistence
Persistent application data MUST use SQLite. Schema changes MUST be explicit
in code or migration scripts, and tests MUST validate behavior that depends on
stored data.

Rationale: SQLite is sufficient for project scope and minimizes operational load.

### IV. PokéAPI as Pokemon Source
Pokemon reference data MUST be fetched from `https://pokeapi.co` (PokéAPI),
either at request time or via explicit local caching. Features that display or
derive Pokemon information MUST not rely on hardcoded Pokemon datasets as the
primary source.

Rationale: The project uses a real external API and stays aligned with current
Pokemon data.

### V. Feature-Level Pytest Coverage
Every user-visible feature MUST include corresponding automated `pytest` tests.
At minimum, each feature requires one passing test that would fail if the
feature regresses. Pull requests that add or change features without tests are
non-compliant.

Rationale: Test coverage is required for grading confidence and safe iteration.

## Additional Constraints

- Authentication is explicitly out of scope. Implementations MUST avoid adding
	login, signup, token, or role-based permission flows unless this constitution
	is amended.
- Prefer the simplest implementation that satisfies current requirements.
	Unnecessary abstractions and speculative architecture are prohibited.

## Development Workflow

- Specification artifacts (`/speckit.specify`, `/speckit.plan`,
	`/speckit.tasks`) MUST reflect this constitution before implementation begins.
- Before merge, contributors MUST run the project test suite with `uv run pytest`.
- Feature completion requires: implementation, tests, and documented behavior
	update in specification artifacts when scope changes.

## Governance

This constitution overrides conflicting project conventions.

Amendment process:
1. Propose constitution changes in writing.
2. Describe the impact on templates and active specs.
3. Update impacted templates in the same change.
4. Record a semantic version bump and amendment date.

Versioning policy:
- MAJOR: incompatible principle removals or redefinitions.
- MINOR: new principle or materially expanded requirement.
- PATCH: clarifications that do not change required behavior.

Compliance review expectations:
- Every plan MUST pass a constitution check before implementation.
- Every task list MUST include test tasks for each feature.
- Every code review MUST verify Flask, SQLite, PokéAPI, and `pytest` coverage
	requirements are met.

**Version**: 1.0.0 | **Ratified**: 2026-03-15 | **Last Amended**: 2026-03-15
