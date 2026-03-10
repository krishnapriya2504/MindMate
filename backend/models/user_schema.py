from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class UserInDB(BaseModel):
    id: str
    username: str
    email: str
    hashed_password: str
    created_at: str


class UserResponse(BaseModel):
    id: str
    username: str
    email: str
    created_at: str
