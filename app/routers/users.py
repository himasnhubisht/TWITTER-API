from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.auth import get_current_user
from app.models import User
from app.schema import UserResponse
from app.crud import users as crud_users

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/{id}", response_model=UserResponse)
def get_profile(id: int, db: Session = Depends(get_db)):
    user = crud_users.get_user_by_id(db, id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/{id}/follow")
def follow(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if id == current_user.id:
        raise HTTPException(status_code=400, detail="You can't follow yourself")
    return crud_users.follow_user(db, current_user.id, id)

@router.delete("/{id}/follow")
def unfollow(id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    result = crud_users.unfollow_user(db, current_user.id, id)
    if not result:
        raise HTTPException(status_code=404, detail="You are not following this user")
    return {"message": "Unfollowed successfully"}