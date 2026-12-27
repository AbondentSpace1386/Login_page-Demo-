from pydantic import ValidationError
from app.schemas import UserCreate

try:
    UserCreate(username="ab", email="wrong", password="hello")
except ValidationError as error:
    for item in error.errors():  # loop over each problem
        print(item["loc"][0], "->", item["msg"])