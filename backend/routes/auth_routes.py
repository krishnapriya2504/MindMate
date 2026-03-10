import uuid
from datetime import datetime

from fastapi import APIRouter, HTTPException

from models.user_schema import UserCreate, LoginRequest
from auth.jwt_handler import create_access_token
from auth.password_utils import hash_password, verify_password
from storage.json_store import append_data, find_one

router = APIRouter()


@router.post("/signup")
def signup(user: UserCreate):
    """Register a new user account."""
    existing_email = find_one("users.json", "email", user.email)
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")

    existing_username = find_one("users.json", "username", user.username)
    if existing_username:
        raise HTTPException(status_code=400, detail="Username already taken")

    user_id = str(uuid.uuid4())
    new_user = {
        "id": user_id,
        "username": user.username,
        "email": user.email,
        "hashed_password": hash_password(user.password),
        "created_at": datetime.utcnow().isoformat(),
    }
    append_data("users.json", new_user)

    token = create_access_token({"sub": user_id, "username": user.username})
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {"id": user_id, "username": user.username},
    }


@router.post("/login")
def login(credentials: LoginRequest):
    """Authenticate a user and return a JWT token."""
    db_user = find_one("users.json", "email", credentials.email)
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(credentials.password, db_user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token(
        {"sub": db_user["id"], "username": db_user["username"]}
    )
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {"id": db_user["id"], "username": db_user["username"]},
    }
