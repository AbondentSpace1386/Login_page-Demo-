from datetime import datetime, timezone

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


# Function: returns the current time in UTC
def utc_now():
    return datetime.now(timezone.utc)


# Class: one User object = one row in the "users" table
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(30), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str | None] = mapped_column(String(100))  # optional
    hashed_password: Mapped[str] = mapped_column(String(128))   # never plain text
    created_at: Mapped[datetime] = mapped_column(default=utc_now)