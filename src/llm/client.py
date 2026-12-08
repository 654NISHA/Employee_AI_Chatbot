from groq import Groq
from src.config.settings import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)   

def get_client():
    """
    Returns the Groq client instance.
    """
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing.")
    return client

if __name__ == "__main__":
    # Example usage
    client = get_client()
    print("Groq client initialized successfully!")