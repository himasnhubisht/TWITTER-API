from sqlalchemy.orm import Session
from app.models import User, Follow
from app.auth import hash_password

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, name: str, email: str, password: str):
    hashed = hash_password(password)
    new_user = User(name=name, email=email, hashed_password=hashed)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# ✅ ADD THESE BELOW

def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def follow_user(db: Session, follower_id: int, followed_id: int):
    follow = Follow(follower_id=follower_id, followed_id=followed_id)
    db.add(follow)
    db.commit()
    return follow

def unfollow_user(db: Session, follower_id: int, followed_id: int):
    follow = db.query(Follow).filter(
        Follow.follower_id == follower_id,
        Follow.followed_id == followed_id
    ).first()
    if not follow:
        return None
    db.delete(follow)
    db.commit()
    return follow