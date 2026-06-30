"""Shared pytest fixtures."""
import pytest

from app import app as flask_app


@pytest.fixture
def client():
    """A Flask test client with CSRF disabled for POST tests."""
    flask_app.config["TESTING"] = True
    flask_app.config["WTF_CSRF_ENABLED"] = False
    with flask_app.test_client() as client:
        yield client
