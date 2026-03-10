from pydantic import BaseModel, Field


class MoodLog(BaseModel):
    id: str
    user_id: str
    mood_level: int = Field(..., ge=1, le=10)
    note: str
    timestamp: str


class MoodCreate(BaseModel):
    mood_level: int = Field(..., ge=1, le=10)
    note: str = ""
