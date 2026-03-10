from typing import List

from fastapi import APIRouter, Depends

from auth.jwt_handler import verify_token
from storage.json_store import find_by_field

router = APIRouter()


@router.get("/conversations")
def get_conversations(user_id: str = Depends(verify_token)):
    """Retrieve all chat conversations for the authenticated user, newest first."""
    chats = find_by_field("chats.json", "user_id", user_id)
    return sorted(chats, key=lambda x: x["timestamp"], reverse=True)
