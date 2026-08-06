from datetime import datetime
from unittest.mock import patch, MagicMock

@patch("api.routes.posts.crud.get_posts_with_votes")
def test_get_posts_success(mock_posts,client):
    mock_posts.return_value = [
        {
            "id":1,
            "title":"Hello",
            "content":"World",
            "votes":5,
            "author_id": 1,
            "created_at": datetime.now(),
            "likes_count": 2,
            "dislikes_count": 3
        }
    ]
    response = client.get("/posts")
    assert response.status_code == 200
    assert len(response.json()) == 1

@patch("api.routes.posts.crud.get_posts_with_votes")
def test_get_posts_empty(mock_posts,client):
    mock_posts.return_value = []
    response = client.get("/posts")
    assert response.status_code == 404
    assert response.json()["detail"] == "Posts not found"

@patch("api.routes.posts.crud.get_post")
def test_get_post_success(mock_post,client):
    post = MagicMock()
    post.id = 1
    post.title = "Test"
    post.content = "Content"
    post.created_at = "2026-01-01"
    post.author.username = "Akk"
    mock_post.return_value = post
    response = client.get("/posts/1")
    assert response.status_code == 200
    data=response.json()
    assert data["id"] == 1
    assert data["author"] == "Akk"

@patch("api.routes.posts.crud.get_post")
def test_get_post_not_found(mock_post,client):
    mock_post.return_value = None
    response = client.get("/posts/1")
    assert response.status_code == 404

@patch("api.routes.posts.crud.create_post")
def test_create_post(mock_create,client):
    mock_create.return_value = {
        "id":1,
        "title":"Test Title",
        "content":"Test Content",
        "created_at":datetime.now()
    }
    response = client.post(
        "/posts",
        json={
            "title":"Test Title",
            "content":"Test Content"
        }
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Test Title"

def test_my_posts(client,mock_db):
    post = MagicMock()
    post.id=1
    post.title="My post"
    query = mock_db.query.return_value
    query.filter.return_value.offset.return_value.limit.return_value.all.return_value=[post]
    response = client.get(
        "/users/1/posts"
    )
    assert response.status_code == 200

@patch("api.routes.posts.crud.update_post")
def test_update_post(mock_update,client):
    mock_update.return_value={
        "id":1,
        "title":"Updated",
        "content":"New"
    }
    response = client.put(
        "/posts/1",
        json={
            "title":"Updated",
            "content":"New"
        }
    )
    assert response.status_code == 200

@patch("api.routes.posts.crud.update_post")
def test_update_post_not_found(mock_update,client):
    mock_update.return_value=None
    response=client.put(
        "/posts/99",
        json={
            "title":"A",
            "content":"B"
        }
    )
    assert response.status_code == 404

@patch("api.routes.posts.crud.delete_post")
def test_delete_post(mock_delete,client):
    mock_delete.return_value=True
    response=client.delete(
        "/posts/1"
    )
    assert response.status_code==200
    assert response.json()=={
        "message":"Post deleted successfully"
    }

@patch("api.routes.posts.crud.delete_post")
def test_delete_post_not_found(mock_delete,client):
    mock_delete.return_value=False
    response=client.delete(
        "/posts/10"
    )
    assert response.status_code==404

@patch("api.routes.posts.crud.like_post")
def test_like_post(mock_like,client):
    mock_like.return_value="liked"
    response=client.post(
        "/posts/1/like"
    )
    assert response.status_code==200
    assert response.json()=={
        "action":"liked"
    }

@patch("api.routes.posts.crud.dislike_post")
def test_dislike_post(mock_dislike,client):
    mock_dislike.return_value="disliked"
    response=client.post(
        "/posts/1/dislike"
    )
    assert response.status_code==200

@patch("api.routes.posts.crud.get_user_vote")
def test_user_vote(mock_vote,client):
    mock_vote.return_value=response=client.get(
        "/posts/1/5/votes"
    )
    assert response.status_code==200
    





