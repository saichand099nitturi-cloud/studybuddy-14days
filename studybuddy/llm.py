import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature: float = 0.3):
    """Return StudyBuddy's chat model, chosen by LLM_PROVIDER in .env."""
    provider = os.getenv("LLM_PROVIDER", "groq")
    if provider == "groq":
        return ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)
    if provider == "ollama":
        return ChatOllama(model="llama3.2", temperature=temperature)
    raise ValueError(f"LLM_PROVIDER must be groq or ollama, not {provider}")


if __name__ == "__main__":
    print(get_llm().invoke("Say hello as StudyBuddy in one line.").content)