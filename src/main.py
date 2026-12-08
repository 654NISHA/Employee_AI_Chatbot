
from fastapi import FastAPI

from src.api.routes import router
from src.logger import logger


# Create FastAPI application
app = FastAPI(
    title="Employee AI Chatbot",
    description="Employee AI Assistant API",
    version="1.0.0"
)

# Register API routes
app.include_router(router)


@app.get("/")
def home():
    """Check whether API is running."""

    return {
        "message": "Employee AI Chatbot API is running."
    }


logger.info("FastAPI application initialized.")
