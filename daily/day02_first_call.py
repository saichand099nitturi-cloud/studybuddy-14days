from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # opens the locker (.env) and reads the key

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)

reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines."),
])

print(reply.content)