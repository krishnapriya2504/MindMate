HARMFUL_KEYWORDS = [
    "kill myself",
    "suicide method",
    "how to die",
    "end my life",
    "self-harm methods",
    "ways to hurt myself",
    "want to die",
    "plan to kill",
]

CRISIS_RESPONSE = (
    "I'm very concerned about what you've shared. Your life matters, "
    "and help is available right now.\n\n"
    "**Crisis Resources:**\n"
    "- **National Suicide Prevention Lifeline:** 988 (call or text)\n"
    "- **Crisis Text Line:** Text HOME to 741741\n"
    "- **International Association for Suicide Prevention:** "
    "https://www.iasp.info/resources/Crisis_Centres/\n\n"
    "Please reach out to one of these services right away. "
    "A trained counselor can provide the support you need. "
    "You don't have to go through this alone."
)


def check_content_safety(message: str) -> dict:
    """Check if user message contains harmful content and return crisis resources if so."""
    message_lower = message.lower()

    for keyword in HARMFUL_KEYWORDS:
        if keyword in message_lower:
            return {"is_safe": False, "response": CRISIS_RESPONSE}

    return {"is_safe": True, "response": None}
