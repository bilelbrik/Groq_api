from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.schema.chat import ChatResponse
from app.services.ai import ask_llm, LLMServiceError
from app.schema.explain import ExplainRequest, ExplainResponse 
router = APIRouter(prefix="/explain", tags=["explain"])





@router.post("", response_model=ExplainResponse)
def explain(request: ExplainRequest):
    
    clean = request.message.strip()
    if not clean:
        raise HTTPException(status_code=400, detail="Message cannot be empty.")
    try:
        return ask_llm(clean)
    except LLMServiceError as error:
        raise HTTPException(status_code=503, detail=str(error))