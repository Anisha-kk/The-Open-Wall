from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import database.crud as crud
from database.db import get_db
from api.schemas import CreateUser, User
from api.auth import create_access_token, verify_password, verify_token,oauth2_scheme


router = APIRouter(tags=["User"])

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

#=============Register new user==============
@router.post("/register")
def register(user: CreateUser,db: Session = Depends(get_db)):
    existing = crud.get_user_by_username(db, user.username)
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )
    new_user = crud.create_user(db,user.username,user.password,user.email)
    token = create_access_token(
            {
                "sub": str(new_user.id),
                "username": new_user.username
            }
        )
        
    return {
        "message": "User created successfully",
        "access_token": token,
        "token_type": "bearer",
        "username": new_user.username,
        "user_id": new_user.id
    }

#=============Login============
@router.post("/login")
def login(credentials: User,db: Session = Depends(get_db)):
    user = crud.get_user_by_username(db,credentials.username)
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
    if not verify_password(credentials.password,user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
    token = create_access_token(
        {
            "sub": str(user.id),
            "username": user.username
        }
    )
    return {
        "access_token": token,
        "token_type": "bearer",
        "user_id": user.id,
        "username": user.username
        }