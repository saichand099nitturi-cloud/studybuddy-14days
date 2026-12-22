from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature: float = 0.3) -> ChatGroq:
    """Return StudyBuddy's chat model. Change the model here, and only here."""
    return ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)


if __name__ == "__main__":
    print(get_llm().invoke("Say hello as StudyBuddy in one line.").content)