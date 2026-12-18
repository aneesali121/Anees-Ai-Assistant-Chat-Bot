
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from guardrail_chatbot import GuardrailChatbot
import uuid

app = FastAPI(title="Anees AI Assistant")

sessions = {}

class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None

@app.get("/")
def home():
    return {"status": "online", "assistant": "Anees AI"}

@app.post("/api/chat")
def chat(request: ChatRequest):
    session_id = request.session_id or str(uuid.uuid4())

    if session_id not in sessions:
        sessions[session_id] = GuardrailChatbot()

    answer = sessions[session_id].ask(request.message)

    return {
        "session_id": session_id,
        "reply": answer
    }
