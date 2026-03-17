"""
Tests for GET / — the Flask route that serves the game board HTML page.

All assertions inspect the raw response bytes only.  No browser automation
is used; JS behaviour is validated manually per quickstart.md.
"""


# ── US1: Serve the Game Board Page ──────────────────────────────────────────

def test_get_root_returns_200(client):
    response = client.get("/")
    assert response.status_code == 200


def test_get_root_content_type_is_html(client):
    response = client.get("/")
    assert "text/html" in response.content_type


def test_get_root_contains_style_block(client):
    response = client.get("/")
    assert b"<style" in response.data


def test_get_root_contains_script_block(client):
    response = client.get("/")
    assert b"<script" in response.data


def test_get_root_contains_game_board_element(client):
    response = client.get("/")
    assert b'id="game-board"' in response.data


# ── US2: Load and Render the Card Grid ──────────────────────────────────────

def test_get_root_contains_api_fetch_call(client):
    response = client.get("/")
    assert b"fetch('/api/game/new')" in response.data


def test_get_root_contains_card_css_class(client):
    response = client.get("/")
    assert b".card" in response.data


# ── US3: Flip a Card to Reveal a Sprite ─────────────────────────────────────

def test_get_root_contains_flipped_css_class(client):
    response = client.get("/")
    assert b".flipped" in response.data


def test_get_root_contains_handle_card_click(client):
    response = client.get("/")
    assert b"handleCardClick" in response.data


# ── US4: Two-Card Flip and Match Detection ───────────────────────────────────

def test_get_root_contains_check_for_match(client):
    response = client.get("/")
    assert b"checkForMatch" in response.data


def test_get_root_contains_set_timeout(client):
    response = client.get("/")
    assert b"setTimeout" in response.data


# ── US5: Move Counter and Timer ──────────────────────────────────────────────

def test_get_root_contains_move_counter_element(client):
    response = client.get("/")
    assert b'id="move-counter"' in response.data


def test_get_root_contains_timer_display_element(client):
    response = client.get("/")
    assert b'id="timer-display"' in response.data


def test_get_root_contains_set_interval(client):
    response = client.get("/")
    assert b"setInterval" in response.data


# ── US6: Win Screen ──────────────────────────────────────────────────────────

def test_get_root_contains_win_overlay_element(client):
    response = client.get("/")
    assert b'id="win-overlay"' in response.data


def test_get_root_contains_play_again_button(client):
    response = client.get("/")
    assert b'id="play-again-btn"' in response.data


def test_get_root_contains_check_win(client):
    response = client.get("/")
    assert b"checkWin" in response.data


def test_get_root_contains_reset_game(client):
    response = client.get("/")
    assert b"resetGame" in response.data


# -- US7: Leaderboard View After Win -----------------------------------------

def test_get_root_contains_leaderboard_panel_markup(client):
    response = client.get("/")
    assert b'id="leaderboard-panel"' in response.data
    assert b'id="main-leaderboard-panel"' in response.data


def test_get_root_contains_leaderboard_table_headers(client):
    response = client.get("/")
    assert b"Rank" in response.data
    assert b"Time (s)" in response.data


def test_get_root_contains_leaderboard_fetch_call(client):
    response = client.get("/")
    assert b"fetch('/api/scores')" in response.data


def test_get_root_contains_leaderboard_empty_state_marker(client):
    response = client.get("/")
    assert b'id="leaderboard-empty-state"' in response.data
    assert b'id="main-leaderboard-empty-state"' in response.data


def test_get_root_contains_auto_load_leaderboard_call_on_win(client):
    response = client.get("/")
    assert b"saveCompletedScore();" in response.data


def test_get_root_contains_player_name_input(client):
    response = client.get("/")
    assert b'id="player-name-input"' in response.data


def test_get_root_contains_main_screen_leaderboard_refresh_on_load(client):
    response = client.get("/")
    assert b"refreshLeaderboard();" in response.data


def test_get_root_contains_score_post_request(client):
    response = client.get("/")
    assert b"method: 'POST'" in response.data
    assert b"player_name" in response.data


def test_get_root_contains_leaderboard_timestamp_formatter(client):
    response = client.get("/")
    assert b"formatLeaderboardTimestamp" in response.data
