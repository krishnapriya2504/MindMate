import os
from typing import List, Optional
from rag_pipeline.vector_store import search_knowledge_base

SYSTEM_PROMPT = """You are MindMate, a compassionate and empathetic AI mental health support companion.

Guidelines:
- Respond with empathy, warmth, and understanding
- Never provide medical diagnoses or prescribe medication
- Suggest healthy coping strategies when appropriate
- Encourage users to seek professional help when needed
- Be non-judgmental and supportive
- If someone expresses thoughts of self-harm, provide crisis hotline numbers
- Keep responses conversational and caring

Relevant context from knowledge base:
{context}

Conversation history:
{history}

User's message: {query}

Respond with empathy and support:"""

EMOTION_KEYWORDS = {
    "anxiety": [
        "anxious", "worried", "nervous", "panic", "fear",
        "stressed", "overwhelming", "restless",
    ],
    "depression": [
        "sad", "hopeless", "worthless", "empty", "depressed",
        "lonely", "tired", "numb",
    ],
    "anger": [
        "angry", "frustrated", "irritated", "furious", "mad", "annoyed",
    ],
    "grief": [
        "loss", "grief", "mourning", "died", "death", "missing someone",
    ],
    "stress": [
        "stressed", "pressure", "overwhelmed", "burnout", "exhausted",
    ],
    "positive": [
        "happy", "grateful", "better", "good", "hopeful", "excited", "great",
    ],
}


def detect_emotion(text: str) -> str:
    """Detect the primary emotion expressed in the user's message."""
    text_lower = text.lower()
    for emotion, keywords in EMOTION_KEYWORDS.items():
        if any(keyword in text_lower for keyword in keywords):
            return emotion
    return "neutral"


async def get_rag_response(
    query: str,
    conversation_history: Optional[List[dict]] = None,
) -> dict:
    """Generate an empathetic response using RAG pipeline."""

    # Search knowledge base for relevant context
    relevant_docs = search_knowledge_base(query, k=3)
    context = "\n".join([doc.page_content for doc in relevant_docs])

    # Format conversation history
    history = ""
    if conversation_history:
        for msg in conversation_history[-5:]:
            history += f"User: {msg['user']}\nMindMate: {msg['bot']}\n"

    # Detect emotion
    emotion = detect_emotion(query)

    # Build the full prompt
    full_prompt = SYSTEM_PROMPT.format(
        context=context,
        history=history,
        query=query,
    )

    # Use Grok (xAI) if API key is available
    api_key = os.getenv("GROK_API_KEY")
    if api_key and api_key != "your-grok-api-key-here":
        try:
            from openai import OpenAI

            client = OpenAI(
                api_key=api_key,
                base_url="https://api.x.ai/v1",
            )
            completion = client.chat.completions.create(
                model="grok-3-latest",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are MindMate, a compassionate AI mental health "
                            "support companion. Be empathetic, non-judgmental, and "
                            "never provide medical diagnoses."
                        ),
                    },
                    {"role": "user", "content": full_prompt},
                ],
                temperature=0.7,
                max_tokens=500,
            )
            response = completion.choices[0].message.content
        except Exception:
            response = _generate_fallback_response(query, context, emotion)
    else:
        response = _generate_fallback_response(query, context, emotion)

    return {"response": response, "emotion": emotion}


def _generate_fallback_response(
    query: str, context: str, emotion: str
) -> str:
    """Generate a context-aware response when no LLM API key is configured."""

    emotion_responses = {
        "anxiety": (
            "I hear that you're feeling anxious, and that's completely valid. "
            "Anxiety is your body's natural response to stress, and there are "
            "techniques that can help you manage it. Would you like to try a "
            "breathing exercise together?"
        ),
        "depression": (
            "I'm sorry you're going through a difficult time. Your feelings "
            "matter, and it takes real courage to share them. You don't have "
            "to face this alone — I'm here to listen."
        ),
        "anger": (
            "It's understandable to feel angry sometimes. Your emotions are "
            "valid and important. Let's explore some healthy ways to process "
            "what you're feeling."
        ),
        "grief": (
            "I'm so sorry for what you're going through. Grief is a deeply "
            "personal experience, and there's no right or wrong way to feel. "
            "Take all the time you need — I'm here to listen."
        ),
        "stress": (
            "It sounds like you're carrying a heavy load right now. Taking a "
            "moment to pause and acknowledge your stress is actually an "
            "important first step. Let's work through this together."
        ),
        "positive": (
            "That's wonderful to hear! Celebrating positive moments is so "
            "important for your mental wellbeing. What's been contributing "
            "to this good feeling?"
        ),
        "neutral": (
            "Thank you for reaching out. I'm here to listen and support you "
            "in whatever way I can. Feel free to share what's on your mind."
        ),
    }

    base_response = emotion_responses.get(emotion, emotion_responses["neutral"])

    if context.strip():
        # Add relevant knowledge base content
        context_snippet = context[:400].strip()
        base_response += (
            f"\n\nHere are some things that might help:\n{context_snippet}"
        )

    base_response += (
        "\n\nRemember, if you're in crisis or need immediate support, "
        "please reach out to a mental health professional or call the "
        "988 Suicide & Crisis Lifeline. You're not alone."
    )

    return base_response
