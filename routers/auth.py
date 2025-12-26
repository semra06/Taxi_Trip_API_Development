from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from database import get_db
from models import User, UserRegister, UserLogin
from security import hash_password, verify_password, create_access_token

router = APIRouter(tags=["Auth"])


@router.post("/register")
def register(data: UserRegister, db: Session = Depends(get_db)):
    if db.exec(select(User).where(User.username == data.username)).first():
        raise HTTPException(status_code=400, detail="Username already exists")

    user = User(
        username=data.username,
        password_hash=hash_password(data.password),
        email=data.email
    )
    db.add(user)
    db.commit()
    return {"message": "User registered"}


@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    user = db.exec(select(User).where(User.username == data.username)).first()
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token(user.username)
    return {"access_token": token, "token_type": "bearer"}
