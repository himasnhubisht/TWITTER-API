from sqlalchemy.orm import Session
from app.models import Post

def create_post(db: Session, title: str, content: str, user_id: int) -> Post:
    new_post = Post(title=title, content=content, user_id=user_id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

def get_all_post(db:Session):
    return db.query(Post).all()

def get_post_byID(db:Session,id:int)->Post:
      return db.query(Post).filter(Post.id==id).first()

def delete_by_id(db:Session,id:int):
     onj=db.query(Post).filter(Post.id==id).first()

     if not onj:
          return onj
     
     db.delete(onj)
     db.commit()
     return onj