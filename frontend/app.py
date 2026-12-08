
import sys
from pathlib import Path

import requests
import streamlit as st

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Import project modules after setting the path
from src.logger import logger


# FastAPI backend URL
API_URL = "http://127.0.0.1:8000/chat"


# Streamlit page configuration
st.set_page_config(
    page_title="Employee AI Chatbot",
    page_icon="🤖",
    layout="centered"
)


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_ended" not in st.session_state:
    st.session_state.chat_ended = False


# Application heading
st.title("🤖 Employee AI Assistant")
st.caption("Your company assistant")


# Clear chat button
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.session_state.chat_ended = False
    logger.info("Chat history cleared.")
    st.rerun()


# Function to call FastAPI
def get_ai_response(user_input: str) -> str:
    """Send employee question to FastAPI."""

    try:
        response = requests.post(
            API_URL,
            json={"message": user_input},
            timeout=60
        )

        response.raise_for_status()

        return response.json()["response"]

    except requests.exceptions.Timeout:
        logger.exception("FastAPI request timed out.")
        return "The AI is taking too long. Please try again."

    except requests.exceptions.RequestException:
        logger.exception("Unable to connect to FastAPI.")
        return "Unable to connect to the chatbot server."

    except Exception:
        logger.exception("Unexpected frontend error.")
        return "Something went wrong. Please try again."


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept employee input
if not st.session_state.chat_ended:

    user_input = st.chat_input("Ask your question...")

    if user_input:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        logger.info("User submitted a question.")

        if user_input.strip().lower() == "exit":
            ai_response = "Goodbye! Have a great day."
            st.session_state.chat_ended = True

        else:
            with st.spinner("AI is thinking..."):
                ai_response = get_ai_response(user_input)

        st.session_state.messages.append({
            "role": "assistant",
            "content": ai_response
        })

        logger.info("AI response displayed.")
        st.rerun()

else:
    st.info("Conversation ended. Click Clear Chat to start again.")
