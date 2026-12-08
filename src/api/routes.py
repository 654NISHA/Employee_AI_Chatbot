from fastapi import APIRouter, HTTPException, logger
from pydantic import BaseModel

from src.services.chat_services import get_chat_response
from src.logger import logger

router = APIRouter()

# Define a Pydantic model for the request body
class ChatRequest(BaseModel):
    user_input: str 

# Response data format
class ChatResponse(BaseModel):
    answer: str

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Endpoint to handle chat requests."""
    try:
        logger.info(f"Received user input: {request.user_input}")
        answer = get_chat_response(request.user_input)
        return ChatResponse(answer=answer)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal Server Error")