
from src.llm.client import get_client
from src.config.settings import GROQ_MODEL
from src.config.prompts import SYSTEM_PROMPT
from src.logger import logger


def get_chat_response(
    user_input: str,
    history: list[dict] | None = None
) -> str:
    """Generate chatbot response using conversation history."""

    try:
        if not user_input.strip():
            raise ValueError("Question cannot be empty.")

        logger.info("Generating chatbot response.")

        client = get_client()

        # Start with the trusted system prompt
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

        # Add previous conversation messages
        if history:
            messages.extend(history[-10:])

        # Add the current user question
        messages.append({
            "role": "user",
            "content": user_input
        })

        # Send complete conversation to Groq
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages
        )

        answer = response.choices[0].message.content

        logger.info("Response generated successfully.")

        return answer or "I don't have enough information to answer."

    except ValueError:
        raise

    except Exception as error:
        logger.exception("Error generating chatbot response.")
        raise RuntimeError("Unable to generate response.") from error
