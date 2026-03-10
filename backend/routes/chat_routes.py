import uuid
from datetime import datetime

from fastapi import APIRouter, Depends

from models.chat_schema import ChatMessage, ChatResponse
from auth.jwt_handler import verify_token
from storage.json_store import append_data
from rag_pipeline.rag_chain import get_rag_response
from utils.moderation import check_content_safety
from utils.memory_manager import get_conversation_memory, add_to_memory

router = APIRouter()


@router.post("/send", response_model=ChatResponse)
async def send_message(
    chat: ChatMessage,
    user_id: str = Depends(verify_token),
):
    """Process a user message and return an empathetic AI response."""
    try:
        # Check content safety first
        safety_result = check_content_safety(chat.message)
        if not safety_result["is_safe"]:
            return ChatResponse(
                response=safety_result["response"],
                emotion_detected="concern",
            )

        # Get conversation memory for multi-turn context
        memory = get_conversation_memory(user_id)

        # Generate response via RAG pipeline
        result = await get_rag_response(chat.message, memory)

        # Persist chat to storage
        chat_record = {
            "id": str(uuid.uuid4()),
            "user_id": user_id,
            "user_message": chat.message,
            "bot_response": result["response"],
            "timestamp": datetime.utcnow().isoformat(),
        }
        append_data("chats.json", chat_record)

        # Update in-memory conversation context
        add_to_memory(user_id, chat.message, result["response"])

        return ChatResponse(
            response=result["response"],
            emotion_detected=result.get("emotion", "neutral"),
        )
    except Exception as e:
        print(f"Error in send_message: {str(e)}")
        raise HTTPException(status_code=500, detail="An error occurred while processing your message. Please try again.")
