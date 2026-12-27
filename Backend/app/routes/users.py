from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import hash_password
from app.database import get_db
from app.models import User
from app.routes.auth import check_duplicates
from app.schemas import UserPatch, UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])


def find_user(user_id: int, db: Session) -> User:
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(404, "User not found")
    return user


# Used by both PUT and PATCH
def save_changes(user: User, changes: dict, db: Session) -> User:
    check_duplicates(db, changes.get("username"), changes.get("email"), user.id)
    if "password" in changes:
        user.hashed_password = hash_password(changes.pop("password"))
    for field, value in changes.items():  # loop over the dictionary
        setattr(user, field, value)
    db.commit()
    return user


@router.get("", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return db.scalars(select(User)).all()


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return find_user(user_id, db)


@router.put("/{user_id}", response_model=UserResponse)
def replace_user(user_id: int, data: UserUpdate, db: Session = Depends(get_db)):
    return save_changes(find_user(user_id, db), data.model_dump(), db)


@router.patch("/{user_id}", response_model=UserResponse)
def modify_user(user_id: int, data: UserPatch, db: Session = Depends(get_db)):
    changes = data.model_dump(exclude_unset=True)  # only fields that were sent
    return save_changes(find_user(user_id, db), changes, db)


@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db.delete(find_user(user_id, db))
    db.commit()