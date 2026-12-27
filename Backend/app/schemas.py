from datetime import datetime
from typing import Annotated

from pydantic import (AfterValidator, BaseModel, ConfigDict, EmailStr,
                      StringConstraints, field_validator)


# Function: loop over the password and check its strength
def check_password(password: str) -> str:
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters")
    if len(password.encode("utf-8")) > 72:  # bcrypt's limit
        raise ValueError("Password is too long (max 72 bytes)")

    has_upper = has_lower = has_digit = False  # boolean variables
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True

    if not (has_upper and has_lower and has_digit):
        raise ValueError("Password needs an uppercase letter, a lowercase letter and a number")
    return password


# Reusable field types
Username = Annotated[str, StringConstraints(
    strip_whitespace=True, to_lower=True,
    min_length=3, max_length=30, pattern=r"^[A-Za-z0-9_]+$")]
Email = Annotated[EmailStr, AfterValidator(str.lower)]
Password = Annotated[str, AfterValidator(check_password)]
FullName = Annotated[str, StringConstraints(strip_whitespace=True, max_length=100)]


class InputModel(BaseModel):
    model_config = ConfigDict(extra="forbid")  # reject unknown fields


class UserCreate(InputModel):     # register
    username: Username
    email: Email
    password: Password
    full_name: FullName | None = None


class UserLogin(InputModel):      # login
    username: Annotated[str, StringConstraints(strip_whitespace=True, to_lower=True)]
    password: str


class UserUpdate(InputModel):     # PUT: replace everything
    username: Username
    email: Email
    password: Password
    full_name: FullName | None = None


class UserPatch(InputModel):      # PATCH: send only what changes
    username: Username | None = None
    email: Email | None = None
    password: Password | None = None
    full_name: FullName | None = None

    # These may be left out, but can't be set to null
    @field_validator("username", "email", "password")
    @classmethod
    def not_null(cls, value):
        if value is None:
            raise ValueError("This field cannot be null")
        return value


class UserResponse(BaseModel):    # output: no password fields
    model_config = ConfigDict(from_attributes=True)  # read from User objects

    id: int
    username: str
    email: str
    full_name: str | None
    created_at: datetime


class Token(BaseModel):           # returned after login
    access_token: str
    token_type: str = "bearer"