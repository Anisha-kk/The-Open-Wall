from unittest.mock import MagicMock, patch
from fastapi import HTTPException

from api.routes.posts import (
    get_posts,
    get_post,
    create_post,
    update_post,
    delete_post,
    like_post,
    dislike_post,
    get_current_user,
    post_votes_by_user
)

@patch("api.routes.posts.verify_token")
@patch("api.routes.posts.crud.get_user_by_user_id")
def test_get_current_user_success(mock_get_user,mock_verify,mock_db,mock_user,):
    mock_verify.return_value = {"sub": "1"}
    mock_get_user.return_value = mock_user
    user = get_current_user(
        token="token",
        db=mock_db
    )
    assert user == mock_user

@patch("api.routes.posts.verify_token")
def test_get_current_user_invalid_token(mock_verify,mock_db,):
    mock_verify.return_value = None
    try:
        get_current_user(
            token="bad_token",
            db=mock_db,
        )
    except HTTPException as e:
        assert e.status_code == 401
        assert e.detail == "Invalid token"

@patch("api.routes.posts.verify_token")
@patch("api.routes.posts.crud.get_user_by_user_id")
def test_get_current_user_not_found(mock_get_user,mock_verify,mock_db,):
    mock_verify.return_value = {"sub": "1"}
    mock_get_user.return_value = None
    try:
        get_current_user(
            token="token",
            db=mock_db,
        )
    except HTTPException as e:
        assert e.status_code == 401
        assert e.detail == "User not found"

@patch("api.routes.posts.crud.get_posts_with_votes")
def test_get_posts_success(mock_posts,mock_db,):
    mock_posts.return_value = ["post1", "post2"]
    result = get_posts(
        page=1,
        db=mock_db,
    )
    assert result == ["post1", "post2"]

@patch("api.routes.posts.crud.get_posts_with_votes")
def test_get_posts_not_found(mock_posts,mock_db,):
    mock_posts.return_value = []
    try:
        get_posts(
            page=1,
            db=mock_db,
        )
    except HTTPException as e:
        assert e.status_code == 404
        assert e.detail == "Posts not found"

@patch("api.routes.posts.crud.get_post")
def test_get_post_success(mock_get_post,mock_db,):
    author = MagicMock(username="Akk")
    post = MagicMock()
    post.id = 1
    post.title = "Hello"
    post.content = "World"
    post.created_at = "today"
    post.author = author
    mock_get_post.return_value = post
    result = get_post(
        1,
        db=mock_db,
    )
    assert result["id"] == 1
    assert result["author"] == "Akk"

@patch("api.routes.posts.crud.get_post")
def test_get_post_not_found(mock_get_post,mock_db,):
    mock_get_post.return_value = None
    try:
        get_post(
            1,
            db=mock_db,
        )
    except HTTPException as e:
        assert e.status_code == 404

@patch("api.routes.posts.crud.create_post")
def test_create_post(mock_create,mock_db,mock_user,sample_post):
    mock_create.return_value = "created"
    result = create_post(
        sample_post,
        user=mock_user,
        db=mock_db,
    )
    assert result == "created"
    mock_create.assert_called_once_with(
        mock_db,
        sample_post,
        author_id=1,
    )

@patch("api.routes.posts.crud.update_post")
def test_update_post(mock_update,mock_db,sample_post,):
    mock_update.return_value = "updated"
    result = update_post(
        1,
        sample_post,
        db=mock_db,
    )
    assert result == "updated"
@patch("api.routes.posts.crud.update_post")
def test_update_post_not_found(mock_update,mock_db,sample_post,):
    mock_update.return_value = None
    try:
        update_post(
            1,
            sample_post,
            db=mock_db,
        )
    except HTTPException as e:
        assert e.status_code == 404

@patch("api.routes.posts.crud.delete_post")
def test_delete_post(mock_delete,mock_db):
    mock_delete.return_value = True
    result = delete_post(
        1,
        db=mock_db,
    )
    assert result == {
        "message": "Post deleted successfully"
    }

@patch("api.routes.posts.crud.delete_post")
def test_delete_post_not_found(mock_delete,mock_db,):
    mock_delete.return_value = False
    try:
        delete_post(
            1,
            db=mock_db,
        )
    except HTTPException as e:
        assert e.status_code == 404

@patch("api.routes.posts.crud.like_post")
def test_like_post(mock_like,mock_db,mock_user,):
    mock_like.return_value = "liked"
    result = like_post(
        1,
        current_user=mock_user,
        db=mock_db,
    )
    assert result == {
        "action": "liked"
    }

@patch("api.routes.posts.crud.dislike_post")
def test_dislike_post(mock_dislike,mock_db,mock_user,):
    mock_dislike.return_value = "disliked"
    result = dislike_post(
        1,
        current_user=mock_user,
        db=mock_db,
    )
    assert result == {
        "action": "disliked"
    }

@patch("api.routes.posts.crud.get_user_vote")
def test_post_votes_by_user(mock_vote,mock_db,mock_user,):
    mock_vote.return_value = 1
    result = post_votes_by_user(
        1,
        current_user=mock_user,
        db=mock_db,
    )
    assert result == {
        "user_vote": 1
    }


