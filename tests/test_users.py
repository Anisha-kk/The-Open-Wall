from unittest.mock import MagicMock
import pytest
from fastapi import HTTPException

import database.crud as crud
from api.schemas import CreateUser
from api.routes.users import (
    get_current_user,
    register,
    login
)
@pytest.fixture
def mock_db():
    return MagicMock()


def test_get_current_user_success(monkeypatch, mock_db):
    user = MagicMock()
    user.id = 1
    user.username = "testuser"
    monkeypatch.setattr(
        "api.routes.users.verify_token",
        lambda token: {"sub": "1"}
    )
    monkeypatch.setattr(
        crud,
        "get_user_by_user_id",
        lambda db, user_id: user
    )
    result = get_current_user("valid_token", mock_db)
    assert result.id == 1
    assert result.username == "testuser"

def test_get_current_user_invalid_token(monkeypatch, mock_db):
    monkeypatch.setattr(
        "api.routes.users.verify_token",
        lambda token: None
    )
    with pytest.raises(HTTPException) as exc:
        get_current_user("badtoken", mock_db)
    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid token"

def test_get_current_user_not_found(monkeypatch, mock_db):
    monkeypatch.setattr(
        "api.routes.users.verify_token",
        lambda token: {"sub": "1"}
    )
    monkeypatch.setattr(
        crud,
        "get_user_by_user_id",
        lambda db, user_id: None
    )
    with pytest.raises(HTTPException) as exc:
        get_current_user("token", mock_db)
    assert exc.value.status_code == 401
    assert exc.value.detail == "User not found"

def test_register_success(monkeypatch, mock_db, sample_user):
    new_user = MagicMock()
    new_user.id = 1
    new_user.username = "testuser"
    monkeypatch.setattr(
        crud,
        "get_user_by_username",
        lambda db, username: None
    )
    monkeypatch.setattr(
        crud,
        "create_user",
        lambda db, username, password: new_user
    )
    monkeypatch.setattr(
        "api.auth.create_access_token",
        lambda payload: "dummy_token"
    )
    result = register(sample_user, mock_db)
    assert result["message"] == "User created successfully"
    assert result["access_token"] is not None
    assert result["username"] == "testuser"
    assert result["user_id"] == 1

def test_register_existing_username(monkeypatch, mock_db, sample_user):
    existing = MagicMock()
    monkeypatch.setattr(
        crud,
        "get_user_by_username",
        lambda db, username: existing
    )
    with pytest.raises(HTTPException) as exc:
        register(sample_user, mock_db)
    assert exc.value.status_code == 400
    assert exc.value.detail == "Username already exists"

def test_login_success(monkeypatch, mock_db, sample_user):
    user = MagicMock()
    user.id = 1
    user.username = "testuser"
    user.hashed_password = "hashed"
    monkeypatch.setattr(
        crud,
        "get_user_by_username",
        lambda db, username: user
    )
    monkeypatch.setattr(
        "api.routes.users.verify_password",
        lambda plain, hashed: True
    )
    monkeypatch.setattr(
        "api.auth.create_access_token",
        lambda payload: "jwt_token"
    )
    result = login(sample_user, mock_db)
    assert result["access_token"] is not None
    assert result["username"] == "testuser"
    assert result["user_id"] == 1

def test_login_user_not_found(monkeypatch, mock_db, sample_user):
    monkeypatch.setattr(
        crud,
        "get_user_by_username",
        lambda db, username: None
    )
    with pytest.raises(HTTPException) as exc:
        login(sample_user, mock_db)
    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid credentials"

def test_login_wrong_password(monkeypatch, mock_db, sample_user):
    user = MagicMock()
    user.id = 1
    user.username = "testuser"
    user.hashed_password = "hashed"
    monkeypatch.setattr(
        crud,
        "get_user_by_username",
        lambda db, username: user
    )
    monkeypatch.setattr(
        "api.routes.users.verify_password",
        lambda plain, hashed: False
    )
    with pytest.raises(HTTPException) as exc:
        login(sample_user, mock_db)
    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid credentials"

