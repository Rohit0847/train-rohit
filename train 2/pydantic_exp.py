from pydantic import BaseModel, EmailStr
from typing import Optional


class User(BaseModel):
    age: int
    email: EmailStr
    is_active: bool = True
    nickname: Optional[str] = None


# Pydantic automatically validates and converts data
user_data = {
    "age": "25",
    "email": "rohit@example.com",
    "is_active": "true"
}

user = User(**user_data)

print(user.age)
print(user.model_dump())