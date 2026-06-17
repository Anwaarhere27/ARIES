from langchain_groq import ChatGroq
from app.core.config import settings


def get_groq_llm():
    if not settings.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing. Add it to your .env file.")

    return ChatGroq(
        api_key=settings.GROQ_API_KEY,
        model=settings.GROQ_MODEL,
        temperature=0.4,
    )