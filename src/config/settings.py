import os

from dotenv import load_dotenv

load_dotenv()

#APP name
APP_NAME = os.getenv("APP_NAME", "Employee AI Chatbot")

# Groq API key and model configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")

# Validate API key and model configuration
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")


