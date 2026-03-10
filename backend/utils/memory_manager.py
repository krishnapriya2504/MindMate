from typing import Dict, List

# In-memory storage for conversation context per user
_conversation_memory: Dict[str, List[dict]] = {}
MAX_MEMORY_LENGTH = 10


def get_conversation_memory(user_id: str) -> List[dict]:
    """Retrieve conversation history for a user."""
    return _conversation_memory.get(user_id, [])


def add_to_memory(user_id: str, user_message: str, bot_response: str) -> None:
    """Add a conversation exchange to the user's memory."""
    if user_id not in _conversation_memory:
        _conversation_memory[user_id] = []

    _conversation_memory[user_id].append({
        "user": user_message,
        "bot": bot_response,
    })

    # Keep only the last N exchanges
    if len(_conversation_memory[user_id]) > MAX_MEMORY_LENGTH:
        _conversation_memory[user_id] = _conversation_memory[user_id][
            -MAX_MEMORY_LENGTH:
        ]


def clear_memory(user_id: str) -> None:
    """Clear a user's conversation memory."""
    _conversation_memory.pop(user_id, None)
