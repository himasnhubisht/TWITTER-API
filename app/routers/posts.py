from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.schema import CreateTweet, PostResponse
from app.auth import get_current_user
from app.models import User
from app import crud
from typing import List

router = APIRouter(prefix="/posts", tags=["Posts"])

@router.post("/", response_model=PostResponse)
def create_post(payload: CreateTweet, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud.posts.create_post(db, payload.title, payload.content, current_user.id)

@router.get("/", response_model=List[PostResponse])
def return_post(db: Session = Depends(get_db)):
    return crud.posts.get_all_post(db)

@router.get("/{id}", response_model=PostResponse)
def return_post_by_id(id:int,db:Session=Depends(get_db)):
    post = crud.posts.get_post_byID(db, id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.delete("/{id}")
def delete_by_id(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    post = crud.posts.delete_by_id(db, id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return {"message": "Post deleted successfully"}