from fastapi import FastAPI
from app.db import Base, engine
from app.models import User, Post, Follow, Like
from app.routers import auth, posts, users, feed

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Twitter API")

app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(users.router)
app.include_router(feed.router)