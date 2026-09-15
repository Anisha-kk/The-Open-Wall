from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from database.db import Base
from sqlalchemy import ForeignKey,UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    author_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at =  Column(DateTime(timezone=True), default=func.now(), onupdate=func.now())
    author = relationship("User")#Class name
    votes = relationship("PostVote", back_populates="post")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=True)
    hashed_password = Column(String(255), nullable=False)
    votes = relationship("PostVote", back_populates="user")

class PostVote(Base):
    __tablename__ = "post_votes"

    id = Column(Integer, primary_key=True)

    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # 1 = like, -1 = dislike
    vote = Column(Integer, nullable=False)

    post = relationship("Post", back_populates="votes")
    user = relationship("User")

    __table_args__ = (
        UniqueConstraint("post_id", "user_id", name="uq_post_user_vote"),
    )