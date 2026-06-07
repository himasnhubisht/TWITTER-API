from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.db import get_db
from app.schema import Register, Token, UserResponse
from app.auth import verify_password, create_token
from app.crud.users import get_user_by_email, create_user

router = APIRouter(tags=["Auth"])


@router.post("/register", response_model=UserResponse)
def register(payload: Register, db: Session = Depends(get_db)):
    # check if email already taken
    existing = get_user_by_email(db, payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    # create and return new user
    return create_user(db, payload.name, payload.email, payload.password)


@router.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # find user by email
    user = get_user_by_email(db, form.username)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # check password
    if not verify_password(form.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # create and return token
    token = create_token(user.email)
    return {"access_token": token, "token_type": "bearer"}