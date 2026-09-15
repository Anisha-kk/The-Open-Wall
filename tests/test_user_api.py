import secrets
from unittest.mock import patch, MagicMock
from api.routes.users import get_current_user
from fastapi import HTTPException
from api.auth import create_access_token, verify_token


@patch("api.routes.users.verify_token")
@patch("api.routes.users.crud.get_user_by_user_id")
def test_get_current_user_success(mock_get_user,mock_verify,mock_db):
    mock_verify.return_value = {
        "sub":"1"
    }
    user = MagicMock()
    user.id = 1
    user.username = "Akk"
    mock_get_user.return_value = user
    result = get_current_user(
        token="valid_token",
        db=mock_db
    )
    assert result == user

@patch("api.routes.users.verify_token")
def test_get_current_user_invalid_token(mock_verify,mock_db):
    mock_verify.return_value = None
    try:
        get_current_user(
            token="wrong",
            db=mock_db
        )
    except HTTPException as e:
        assert e.status_code == 401
        assert e.detail == "Invalid token"

@patch("api.routes.users.verify_token")
@patch("api.routes.users.crud.get_user_by_user_id")
def test_get_current_user_not_found(mock_get_user,mock_verify,mock_db):
    mock_verify.return_value={
        "sub":"10"
    }
    mock_get_user.return_value=None
    try:
        get_current_user(
            token="token",
            db=mock_db
        )
    except Exception as e:
        assert e.status_code == 401

@patch("api.routes.users.create_access_token")
@patch("api.routes.users.crud.create_user")
@patch("api.routes.users.crud.get_user_by_username")
def test_register_success(mock_existing,mock_create,mock_token,client):
    mock_existing.return_value=None
    user = MagicMock()
    user.id=1
    user.username="Akk"
    mock_create.return_value=user
    mock_token.return_value="fake.jwt.token"
    response = client.post(
        "/register",
        json={
            "username":"Akk",
            "password":"password123"
        }
    )
    assert response.status_code == 200
    data=response.json()
    assert data["message"]=="User created successfully"
    assert data["access_token"]=="fake.jwt.token"
    assert data["token_type"]=="bearer"
    assert data["username"]=="Akk"
    assert data["user_id"]==1

@patch("api.routes.users.crud.get_user_by_username")
def test_register_existing_user(mock_existing,client):
    mock_existing.return_value = MagicMock()
    response = client.post(
        "/register",
        json={
            "username":"Akk",
            "password":"password123"
        }
    )
    assert response.status_code==400
    assert response.json()=={
        "detail":"Username already exists"
    }

@patch("api.routes.users.crud.get_user_by_username")
def test_register_empty_username(mock_existing,client):
    mock_existing.return_value = MagicMock()
    response = client.post(
        "/register",
        json={
            "username":"",
            "password":"password123"
        }
    )
    assert response.status_code==400
    assert response.json()=={
        "detail":"Username cannot be empty"
    }

@patch("api.routes.users.crud.get_user_by_username")
def test_register_empty_password(mock_existing,client):
    mock_existing.return_value = MagicMock()
    response = client.post(
        "/register",
        json={
            "username":"Abcdefg",
            "password":""
        }
    )
    assert response.status_code==400
    assert response.json()=={
        "detail":"Password cannot be empty"
    }

@patch("api.routes.users.crud.get_user_by_username")
def test_register_password_less_than_8_characters(mock_existing,client):
    mock_existing.return_value = MagicMock()
    response = client.post(
        "/register",
        json={
            "username":"Aabb",
            "password":"pass"
        }
    )
    assert response.status_code==400
    assert response.json()=={
        "detail":"Password should have 8 or more characters"
    }

@patch("api.routes.users.create_access_token")
@patch("api.routes.users.verify_password")
@patch("api.routes.users.crud.get_user_by_username")
def test_login_success(mock_get_user,mock_verify_password,mock_token,client):
    user = MagicMock()
    user.id=1
    user.username="Akk"
    user.hashed_password="hashed"
    mock_get_user.return_value=user
    mock_verify_password.return_value=True
    mock_token.return_value="jwt.token"
    response=client.post(
        "/login",
        json={
            "username":"Akk",
            "password":"password123"
        }
    )
    assert response.status_code==200
    data=response.json()
    assert data["access_token"]=="jwt.token"
    assert data["token_type"]=="bearer"
    assert data["username"]=="Akk"
    assert data["user_id"]==1

@patch("api.routes.users.crud.get_user_by_username")
def test_login_user_not_found(mock_user,client):
    mock_user.return_value=None
    response=client.post(
        "/login",
        json={
            "username":"wrong",
            "password":"password"
        }
    )
    assert response.status_code==401
    assert response.json()=={
        "detail":"Invalid credentials"
    }

@patch("api.routes.users.verify_password")
@patch("api.routes.users.crud.get_user_by_username")
def test_login_wrong_password(mock_get_user,mock_verify,client):
    user=MagicMock()
    user.username="Akk"
    user.hashed_password="hashed"
    mock_get_user.return_value=user
    mock_verify.return_value=False
    response=client.post(
        "/login",
        json={
            "username":"Akk",
            "password":"wrongpassword"
        }
    )
    assert response.status_code==401
    assert response.json()=={
        "detail":"Invalid credentials"
    }

@patch("api.routes.users.crud.get_user_by_username")
@patch("api.routes.users.crud.create_user")
def test_register_returns_real_token(mock_create, mock_get_user, client):
    mock_get_user.return_value = None
    user = MagicMock()
    user.id = 1
    user.username = "Abcd"
    mock_create.return_value = user
    response = client.post(
        "/register",
        json={
            "username": "Abcd",
            "password": "password123"
        }
    )
    assert response.status_code == 200

def test_token_is_valid():
    token=create_access_token(
        {
            "sub":"1",
            "username":"Akk"
        }
    )
    payload=verify_token(token)
    assert payload["sub"]=="1"

