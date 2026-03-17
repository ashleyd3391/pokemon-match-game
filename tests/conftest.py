import pytest

from backend.app import create_app


@pytest.fixture
def app(tmp_path):
    db_path = tmp_path / "leaderboard-test.db"
    return create_app(testing=True, leaderboard_db_path=str(db_path))


@pytest.fixture
def client(app):
    return app.test_client()
