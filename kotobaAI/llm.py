
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature=0.3, model_name=None):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing from .env")

    if model_name is None:
        model_name = os.getenv("GROQ_MODEL2")

    if not model_name:
        raise ValueError("GROQ_MODEL2 is missing from .env")

    llm = ChatGroq(
        model=model_name,
        temperature=temperature,
        api_key=api_key
    )

    return llm
