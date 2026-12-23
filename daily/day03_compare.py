import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

models = {
    "Large (Groq)": ChatGroq(model="openai/gpt-oss-120b", temperature=0),
    "Small (Groq)": ChatGroq(model="openai/gpt-oss-20b", temperature=0),
    "Local (Ollama)": ChatOllama(model="llama3.2", temperature=0),
}
prompts = [
    "What is a shortcut in Microsoft Fabric OneLake? Answer in 3 lines.",
    "A team needs 48 runs from 24 balls. They score 10 runs in the next 6 balls. What run rate per over do they need now?",
    "Give exactly 3 flashcards on Delta tables, each under 15 words.",
]

models["Local (Ollama)"].invoke("hi")  # load Llama first, so the timing is fair

with open("daily/day03_results.md", "w", encoding="utf-8") as file:
    for prompt in prompts:
        for name, model in models.items():
            start = time.time()
            answer = model.invoke(prompt).content
            text = f"\n## {name}: {time.time() - start:.1f}s\n**{prompt}**\n\n{answer}\n"
            print(text)
            file.write(text)