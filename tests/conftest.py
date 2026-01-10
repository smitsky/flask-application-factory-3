import pytest
from app import create_app

@pytest.fixture
def app():
    # Create the app with a configuration for testing
    app = create_app({
        'TESTING': True,
        'DATABASE': ':memory:', # This tells SQLite to run in RAM, not on disk
    })

    yield app

@pytest.fixture
def client(app):
    # This fixture provides a "virtual browser" to make requests
    return app.test_client()