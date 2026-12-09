from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.services.chat_services import get_chat_response
from src.logger import logger

from typing import Literal

router = APIRouter()

# Structure of each previous conversation message
class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str

# Define a Pydantic model for the request body
class ChatRequest(BaseModel):
    user_input: str 
    history: list[ChatMessage] = []  

# Response data format
class ChatResponse(BaseModel):
    response: str

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Endpoint to handle chat requests."""
    try:
        logger.info(f"Received user input: {request.user_input}")

        # Convert history objects into dictionaries
        history = [
            item.model_dump()
            for item in request.history
        ]

        answer = get_chat_response(
            request.user_input, 
            history=history)
        
        return ChatResponse(response=answer)
   
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
   
    except RuntimeError:
        logger.exception("Chat API failed.")

        raise HTTPException(
            status_code=502,
            detail="Unable to generate response."
        )