from sqlalchemy import case, func
from sqlalchemy.orm import Session
import database.models as models
from api.auth import hash_password

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_user_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def create_user(db: Session, username: str, password: str):
    user = models.User(
        username=username,
        hashed_password=hash_password(password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def create_post(db: Session, post, author_id: int):
    db_post = models.Post(
        title=post.title,
        content=post.content,
        author_id=author_id
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

'''
def get_posts(db: Session,skip: int = 0, limit: int = 5):
    return db.query(models.Post)\
        .order_by(models.Post.created_at.desc())\
        .offset(skip)\
        .limit(limit)\
        .all()
'''
def get_posts_with_votes(db: Session, skip: int = 0, limit: int = 5):
    rows=(
        db.query(
            models.Post,
            func.sum(
                case((models.PostVote.vote == 1, 1), else_=0)
            ).label("likes_count"),
            func.sum(
                case((models.PostVote.vote == -1, 1), else_=0)
            ).label("dislikes_count")
        )
        .outerjoin(
            models.PostVote,
            models.Post.id == models.PostVote.post_id
        )
        .group_by(models.Post.id)
        .order_by(models.Post.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
    result = []

    for post, likes, dislikes in rows:
        result.append({
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "author_id": post.author_id,
            "created_at": post.created_at,
            "likes_count": likes or 0,
            "dislikes_count": dislikes or 0
        })

    return result

def get_post(db: Session, post_id: int):
    return db.query(models.Post).filter(models.Post.id == post_id).first()

def get_posts_by_user(db: Session, user_id: int):
    return db.query(models.Post).filter(models.Post.author_id == user_id).all()

def update_post(db: Session, post_id: int, title: str, content: str):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if post:
        post.title = title
        post.content = content
        db.commit()
        db.refresh(post)
    return post

def delete_post(db: Session, post_id: int):
    post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if post:
        db.delete(post)
        db.commit()
    return post

def like_post(db: Session, post_id: int,user_id:int):
    vote = db.query(models.PostVote).filter(
        models.PostVote.post_id == post_id,
        models.PostVote.user_id == user_id
    ).first()
    if vote:
        if vote.vote == 1:
            # Undo like
            db.delete(vote)
            action = "like_removed"
        else:
            # Change dislike -> like
            vote.vote = 1
            action = "liked"
    else:
        # New like
        vote = models.PostVote(
            post_id=post_id,
            user_id=user_id,
            vote=1
        )
        db.add(vote)
        action = "liked"

    db.commit()
    return action

 
def dislike_post(db: Session, post_id: int,user_id:int):
    vote = db.query(models.PostVote).filter(
        models.PostVote.post_id == post_id,
        models.PostVote.user_id == user_id
    ).first()
    if vote:
        if vote.vote == -1:
            # Undo dislike
            db.delete(vote)
            action = "dislike_removed"
        else:
            # Change like -> dislike
            vote.vote = -1
            action = "disliked"
    else:
        vote = models.PostVote(
            post_id=post_id,
            user_id=user_id,
            vote=-1
        )
        db.add(vote)
        action = "disliked"

    db.commit()
    return action

def get_user_vote(db: Session, post_id: int, user_id: int):
    """
    Return values:
    1  -> user liked
    -1 -> user disliked
    0  -> no vote
    """
    vote = db.query(models.PostVote).filter(
        models.PostVote.post_id == post_id,
        models.PostVote.user_id == user_id
    ).first()
    if not vote:
        return 0
    return vote.vote 

'''
def get_post_votes(db: Session, post_id: int):
    likes, dislikes = db.query(
        func.sum(case((models.PostVote.vote == 1, 1), else_=0)),
        func.sum(case((models.PostVote.vote == -1, 1), else_=0))
    ).filter(
        models.PostVote.post_id == post_id
    ).first()#To ensure that a single row of 2 values(which is the only result) is returned - Eg. (10,3), instead of the counts returning as a list Eg. [(10,3)], for easy unpacking

    return {
        "likes_count": likes or 0,
        "dislikes_count": dislikes or 0
    }
'''

