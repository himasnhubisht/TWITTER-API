from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.auth import get_current_user
from app.models import User, Post, Follow
from app.schema import PostResponse
from typing import List

router = APIRouter(prefix="/feed", tags=["Feed"])

@router.get("/", response_model=List[PostResponse])
def get_feed(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # get all users that current_user follows
    followed = db.query(Follow.followed_id).filter(Follow.follower_id == current_user.id).all()
    followed_ids = [f[0] for f in followed]

    # get posts from those users
    posts = db.query(Post).filter(Post.user_id.in_(followed_ids)).all()
    return posts