
from src.llm.client import get_client
from src.config.settings import GROQ_MODEL
from src.config.prompts import SYSTEM_PROMPT
from src.logger import logger


def get_chat_response(user_input: str) -> str:
    """Generate chatbot response using Groq."""

    try:
        if not user_input.strip():
            raise ValueError("Question cannot be empty.")

        logger.info("Generating chatbot response.")

        client = get_client()

        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_input}
            ]
        )

        answer = response.choices[0].message.content

        logger.info("Response generated successfully.")

        return answer or "I don't have enough information to answer."

    except ValueError:
        raise

    except Exception as error:
        logger.exception("Error generating chatbot response.")
        raise RuntimeError("Unable to generate response.") from error
