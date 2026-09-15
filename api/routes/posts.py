from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import database.models as models
import database.crud as crud
from database.db import get_db
from api.schemas import  PostResponse, PostCreate,PostWithVotes
from api.auth import verify_token,oauth2_scheme

router = APIRouter(tags=["Posts"])

#Get current user
def get_current_user(token: str = Depends(oauth2_scheme),db: Session = Depends(get_db)):
    payload = verify_token(token)
    if payload is None:
        raise HTTPException(status_code=401,detail="Invalid token")
    user = crud.get_user_by_user_id(db,int(payload["sub"]))
    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )
    return user

#============Get all posts============
@router.get("/posts", response_model=list[PostWithVotes])
def get_posts(page: int = 1,db: Session = Depends(get_db)):
    limit = 5
    skip = (page - 1) * limit
    posts=crud.get_posts_with_votes(
        db,
        skip=skip,
        limit=limit
    )
    if not posts:
        raise HTTPException(
                status_code=404,
                detail="Posts not found"
        )
    return posts
    
#============Get one post============
@router.get("/posts/{post_id}")
def get_post(post_id: int,db: Session = Depends(get_db)):
    post = crud.get_post(db, post_id)
    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )
    return {
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "created_at": post.created_at,
        "author": post.author.username, #Possible because of relationship attribute in posts table
    }

#============Create posts============
@router.post("/posts", response_model=PostResponse)
def create_post(post: PostCreate,user=Depends(get_current_user),db: Session = Depends(get_db)):
    return crud.create_post(
        db,
        post,
        author_id=user.id
    )

#============Display only the posts of the logged in user============
@router.get("/users/{user_id}/posts")
def my_posts(user=Depends(get_current_user),page: int = 1,db: Session = Depends(get_db)):
    limit = 5
    skip = (page - 1) * limit
    posts = (
        db.query(models.Post)
        .filter(models.Post.author_id == user.id)
        .offset(skip)
        .limit(limit)
        .all()
    )
    return posts

#=====Update post=====
@router.put("/posts/{post_id}")
def update_post(post_id: int,updated_post: PostCreate,current_user=Depends(get_current_user),db: Session = Depends(get_db)):
    post = crud.get_post(db, post_id)#Get the post
    #Selected post not found
    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )
    #The author of the post is not the logged in user - should not allow updation
    if post.author_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You can only update your own posts"
        )
    #Succesful updation
    post = crud.update_post(
        db,
        post_id,
        updated_post.title,
        updated_post.content
    )
    return post

#=====Delete post=====
@router.delete("/posts/{post_id}")
def delete_post(post_id: int,current_user=Depends(get_current_user),db: Session = Depends(get_db)):
    post = crud.get_post(db, post_id)
    #If selected post does not exist
    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )
    #The author of the post is not the logged in user - should not allow deletion
    if post.author_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You can only delete your own posts"
        )

    deleted = crud.delete_post(db, post_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return {
        "message": "Post deleted successfully"
    }

#===========Like a post===========
@router.post("/posts/{post_id}/like")
def like_post(post_id: int,current_user = Depends(get_current_user),db: Session = Depends(get_db)):
    result = crud.like_post(
        db,
        post_id,
        current_user.id
    )
    return {
        "action": result
    }

#===========Dislike a post===========
@router.post("/posts/{post_id}/dislike")
def dislike_post(post_id: int,current_user= Depends(get_current_user),db: Session = Depends(get_db)):
    result = crud.dislike_post(
        db,
        post_id,
        current_user.id
    )
    return {
        "action": result
    }

#===========Get user votes for a post==========
@router.get("/posts/{post_id}/{user_id}/votes")
def post_votes_by_user(post_id: int,current_user= Depends(get_current_user),db: Session = Depends(get_db)):
    return {
        "user_vote": crud.get_user_vote(db,post_id,current_user.id),
    }




