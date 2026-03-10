from pydantic import BaseModel


class ChatMessage(BaseModel):
    message: str


class ChatHistory(BaseModel):
    id: str
    user_id: str
    user_message: str
    bot_response: str
    timestamp: str


class ChatResponse(BaseModel):
    response: str
    emotion_detected: str
