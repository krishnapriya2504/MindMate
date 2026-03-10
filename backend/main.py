from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from routes.auth_routes import router as auth_router
from routes.chat_routes import router as chat_router
from routes.mood_routes import router as mood_router
from routes.history_routes import router as history_router

load_dotenv()

app = FastAPI(
    title="MindMate API",
    description="AI Mental Health Chatbot Backend",
    version="1.0.0",
)

# CORS — allow React dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(chat_router, prefix="/api/chat", tags=["Chat"])
app.include_router(mood_router, prefix="/api/mood", tags=["Mood"])
app.include_router(history_router, prefix="/api/history", tags=["History"])


@app.get("/")
def root():
    return {"message": "MindMate API is running"}
