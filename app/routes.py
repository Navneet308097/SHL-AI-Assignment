from fastapi import APIRouter

from app.models import ChatRequest
from app.agent import chat

router = APIRouter()


@router.get("/health")
async def health():
    return {
        "status": "ok"
    }


@router.post("/chat")
async def chatbot(request: ChatRequest):
    return chat(request.messages)