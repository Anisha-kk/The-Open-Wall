from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class PostCreate(BaseModel):
    title: str
    content: str

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime
    '''
    “Allow reading object attributes like post.title instead of only dictionary keys like post['title'].”Without it, FastAPI expects a dict.
    But SQLAlchemy returns a model instance, not a dict.
    '''
    model_config = {
    "from_attributes": True
    }


class CreateUser(BaseModel):
    username: str = Field(min_length=1)
    email: EmailStr
    password: str = Field(min_length=8)

class User(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)

class PostWithVotes(BaseModel):
    id: int
    title: str
    content: str
    author_id: int
    created_at: datetime
    likes_count: int
    dislikes_count: int
