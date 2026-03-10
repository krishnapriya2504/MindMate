import uuid
from datetime import datetime
from typing import List

from fastapi import APIRouter, Depends

from models.mood_schema import MoodCreate, MoodLog
from auth.jwt_handler import verify_token
from storage.json_store import append_data, find_by_field

router = APIRouter()


@router.post("/log", response_model=MoodLog)
def log_mood(
    mood: MoodCreate,
    user_id: str = Depends(verify_token),
):
    """Log a mood entry for the authenticated user."""
    mood_record = MoodLog(
        id=str(uuid.uuid4()),
        user_id=user_id,
        mood_level=mood.mood_level,
        note=mood.note,
        timestamp=datetime.utcnow().isoformat(),
    )
    append_data("moods.json", mood_record.dict())
    return mood_record


@router.get("/history", response_model=List[MoodLog])
def get_mood_history(user_id: str = Depends(verify_token)):
    """Retrieve all mood entries for the authenticated user."""
    moods = find_by_field("moods.json", "user_id", user_id)
    return moods
