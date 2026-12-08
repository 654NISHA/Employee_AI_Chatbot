
from src.config import settings


def test_app_name():
    assert settings.APP_NAME == "Employee AI Chatbot"


def test_groq_api_key_exists():
    assert settings.GROQ_API_KEY is not None


def test_groq_model_exists():
    assert settings.GROQ_MODEL is not None
