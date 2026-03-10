from pydantic import BaseModel


class Session(BaseModel):
    id: str
    user_id: str
    session_token: str
    created_at: str
