"""
Pydantic-схемы для пользователя.
"""
from pydantic import BaseModel, Field

class UserCredentialsSchema(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=6)

class UserResponseSchema(BaseModel):
    id: int
    username: str