from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ─── AUTH ───────────────────────────────────────

class Register(BaseModel):
    name: str
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str          # always "bearer"


# ─── USER ───────────────────────────────────────

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True   # ← lets pydantic read SQLAlchemy objects directly


# ─── POST ───────────────────────────────────────

class CreateTweet(BaseModel):
    title: str
    content: str

class UpdateTweet(BaseModel):
    title: Optional[str] = None    # ← optional, user may only update content
    content: Optional[str] = None

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True