from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.ai import ask_llm, LLMServiceError
from app.schema.chat import ChatRequest, ChatResponse
router = APIRouter(prefix="/chat", tags=["chat"])





@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):
    clean = request.message.strip()
    if not clean:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")
    try:
        return ask_llm(clean)
    except LLMServiceError as error:
        raise HTTPException(status_code=503, detail=str(error))