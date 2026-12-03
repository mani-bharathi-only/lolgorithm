from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import User

router = APIRouter(prefix="/api/users", tags=["Users"])


# CREATE USER
@router.post("/")
def create_user(
    username: str,
    email: str,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        (User.username == username) |
        (User.email == email)
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Username or email already exists"
        )

    new_user = User(
        username=username,
        email=email,
        hashed_password="temporary-placeholder"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User created successfully",
        "id": new_user.id,
        "username": new_user.username
    }


# READ USERS
@router.get("/")
def get_users(db: Session = Depends(get_db)):

    users = db.query(User).all()

    return users