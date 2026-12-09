
import sys
from pathlib import Path

import requests
import streamlit as st


# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Import project modules
from src.logger import logger


# FastAPI backend URL
API_URL = "http://127.0.0.1:8000/chat"


# Streamlit page configuration
st.set_page_config(
    page_title="Employee AI Chatbot",
    page_icon="🤖",
    layout="centered"
)


# Initialize session state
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
    """Send current question and previous conversation to FastAPI."""

    try:
        # Get previous messages (exclude current question)
        history = st.session_state.messages[:-1]

        logger.info("Sending chat request to FastAPI.")

        response = requests.post(
            API_URL,
            json={
                "user_input": user_input,
                "history": history
            },
            timeout=60
        )

        # Handle API errors
        if response.status_code != 200:
            logger.error(
                "API error. Status: %s, Details: %s",
                response.status_code,
                response.text
            )

            return f"API Error ({response.status_code}): {response.text}"

        # Extract AI response
        answer = response.json()["response"]

        logger.info("AI response received successfully.")

        return answer

    except requests.RequestException:
        logger.exception("Error communicating with Chat API.")

        return "Unable to connect to the chatbot. Please try again."

    except (ValueError, KeyError):
        logger.exception("Invalid API response.")

        return "Invalid response received from the chatbot."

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

        # Store current user question
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        logger.info("User submitted a question.")

        # Handle exit command
        if user_input.strip().lower() == "exit":

            ai_response = "Goodbye! Have a great day."
            st.session_state.chat_ended = True

        else:

            with st.spinner("AI is thinking..."):
                ai_response = get_ai_response(user_input)

        # Store AI response
        st.session_state.messages.append({
            "role": "assistant",
            "content": ai_response
        })

        logger.info("AI response displayed.")

        st.rerun()


else:
    st.info("Conversation ended. Click Clear Chat to start again.")
