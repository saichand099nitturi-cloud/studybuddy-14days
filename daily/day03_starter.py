import time
from langchain_ollama import ChatOllama
from studybuddy.llm import get_llm

models = {"groq": get_llm(), "local": ChatOllama(model="llama3.2")}

for name, model in models.items():
    start = time.time()
    answer = model.invoke("What is generative AI? Answer in one line.").content
    print(f"{name}: {time.time() - start:.1f}s -> {answer}")