# MindMate - AI Mental Health Chatbot

MindMate is a generative AI mental health chatbot that provides empathetic emotional support using Retrieval-Augmented Generation (RAG) and Large Language Models (LLMs).

## Features

- AI-powered empathetic chat support
- Mood tracking with Chart.js visualization
- Conversation history
- Secure JWT authentication
- Safety content filtering for harmful queries
- Multi-turn conversation memory
- RAG-powered knowledge base

## Tech Stack

**Frontend:** React.js, Chart.js, Axios, React Router

**Backend:** FastAPI, Python

**AI/ML:** LangChain, ChromaDB, Sentence-Transformers, OpenAI GPT

**Storage:** JSON file-based with Pydantic schemas

**Auth:** JWT (python-jose) with bcrypt password hashing (passlib)

## Prerequisites

- Python 3.9+
- Node.js 16+
- OpenAI API key (optional — fallback responses work without it)

## Setup

### Backend

1. Navigate to the backend directory:
   ```
   cd backend
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate        # Windows
   # source venv/bin/activate   # macOS/Linux
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Copy the environment file and configure:
   ```
   copy .env.example .env
   ```
   Optionally add your OpenAI API key to `.env`.

5. Start the server:
   ```
   uvicorn main:app --reload
   ```
   The API will be available at `http://localhost:8000`.

### Frontend

1. Navigate to the frontend directory:
   ```
   cd frontend
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Start the development server:
   ```
   npm start
   ```
   The app will open at `http://localhost:3000`.

## API Endpoints

| Method | Endpoint                  | Description              |
|--------|---------------------------|--------------------------|
| POST   | /api/auth/signup          | Create a new account     |
| POST   | /api/auth/login           | Login to account         |
| POST   | /api/chat/send            | Send a message           |
| POST   | /api/mood/log             | Log a mood entry         |
| GET    | /api/mood/history         | Get mood history         |
| GET    | /api/history/conversations| Get chat history         |

## Project Structure

```
MindMate/
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── chat_routes.py
│   │   ├── mood_routes.py
│   │   └── history_routes.py
│   ├── rag_pipeline/
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   └── rag_chain.py
│   ├── models/
│   │   ├── user_schema.py
│   │   ├── chat_schema.py
│   │   ├── mood_schema.py
│   │   └── session_schema.py
│   ├── storage/
│   │   ├── json_store.py
│   │   ├── users.json
│   │   ├── chats.json
│   │   ├── moods.json
│   │   └── sessions.json
│   ├── auth/
│   │   ├── jwt_handler.py
│   │   └── password_utils.py
│   └── utils/
│       ├── moderation.py
│       └── memory_manager.py
├── frontend/
│   ├── package.json
│   ├── public/
│   │   └── index.html
│   └── src/
│       ├── App.js
│       ├── components/
│       │   ├── ChatWindow.js
│       │   ├── MessageBubble.js
│       │   ├── MoodTracker.js
│       │   └── Sidebar.js
│       ├── pages/
│       │   ├── Login.js
│       │   ├── Signup.js
│       │   ├── Dashboard.js
│       │   ├── ChatPage.js
│       │   └── HistoryPage.js
│       └── services/
│           └── api.js
├── knowledge_base/
│   ├── anxiety.txt
│   ├── depression.txt
│   └── coping_strategies.txt
└── README.md
```

## Disclaimer

MindMate is an AI chatbot designed to provide emotional support and is **NOT** a substitute for professional mental health care. If you are in crisis, please contact:

- **National Suicide Prevention Lifeline:** 988
- **Crisis Text Line:** Text HOME to 741741
