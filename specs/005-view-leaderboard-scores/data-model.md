# Data Model: View Leaderboard Scores

## Entity: LeaderboardRow

Purpose: One persisted score row already stored in SQLite `leaderboard` table.

Fields:
- `id` (int): Auto-increment primary key.
- `name` (str): Player display name.
- `moves` (int): Completed-game move count.
- `time_seconds` (int): Completed-game elapsed time in seconds.
- `created_at` (str): ISO 8601 UTC timestamp generated on save.

Validation Rules:
- `name` is non-empty.
- `moves` > 0.
- `time_seconds` >= 0.

## Entity: RankedLeaderboardEntry

Purpose: API response representation for leaderboard retrieval.

Fields:
- `rank` (int): Sequential rank in sorted result set (1-based).
- `name` (str): Player display name.
- `moves` (int): Completed-game move count.
- `time_seconds` (int): Completed-game elapsed time.
- `created_at` (str): Timestamp as stored in DB.

Derivation Rules:
- Source rows are ordered by `moves ASC`, then `time_seconds ASC`, then `id ASC`.
- `rank` is assigned by position in sorted top-10 list.

## Entity: LeaderboardResponse

Purpose: Successful JSON response payload for `GET /api/scores`.

Fields:
- `scores` (list[RankedLeaderboardEntry]): Top ranked entries, max length 10.

Validation Rules:
- `scores` key must always be present on 200 responses.
- `scores` may be empty (`[]`) when table has no rows.

## Entity: LeaderboardErrorResponse

Purpose: Error payload for failed leaderboard reads.

Fields:
- `error` (str): Safe, human-readable failure message.

Validation Rules:
- `error` must be present on non-2xx endpoint responses.
