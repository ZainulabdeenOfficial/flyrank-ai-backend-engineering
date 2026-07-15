from uuid import UUID, uuid4

from pydantic import BaseModel, EmailStr


class User(BaseModel):
    id: UUID
    email: str
    hashed_password: str


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: UUID
    email: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
