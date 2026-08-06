from api.schemas import CreateUser, PostCreate
import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock

from api.main import app
from database.db import get_db
from api.routes.posts import get_current_user


@pytest.fixture
def mock_db():
    return MagicMock()


@pytest.fixture
def mock_user():
    user = MagicMock()
    user.id = 1
    user.username = "Akk"
    return user


@pytest.fixture
def client(mock_db, mock_user):

    def override_db():
        return mock_db

    def override_user():
        return mock_user

    app.dependency_overrides[get_db] = override_db
    app.dependency_overrides[get_current_user] = override_user

    yield TestClient(app)

    app.dependency_overrides.clear()

@pytest.fixture
def sample_post():
    return PostCreate(
        title="Test Title",
        content="Test Content"
    )

@pytest.fixture
def sample_user():
    return CreateUser(
        username="testuser",
        password="password123"
    )