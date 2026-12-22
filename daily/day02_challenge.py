from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

MODEL = "openai/gpt-oss-120b"
QUESTION = "What is a data lakehouse? Answer in under 60 words."

ROLES = {
    "Indian grandmother": "You are a loving Indian grandmother. Explain tech patiently to your grandchild, using only things from your kitchen.",
    "Grumpy data architect": "You are a grumpy senior data architect interviewing a candidate. Be strict, precise and hard to impress.",
    "Last-over commentator": "You are an overexcited cricket commentator in the last over of a final. Explain everything as live commentary.",
}

results = []


def ask(title, system, temperature):
    llm = ChatGroq(model=MODEL, temperature=temperature)
    reply = llm.invoke([("system", system), ("human", QUESTION)])
    block = f"## {title}\n\n{reply.content}\n"
    print(block)
    results.append(block)


# Part 1: same question, 3 different system messages
for name, system in ROLES.items():
    ask(name, system, 0.3)

# Part 2: same question and role, temperature 0 vs 1, two tries each
for temperature in (0, 1):
    for attempt in (1, 2):
        ask(f"Temperature {temperature}, try {attempt}", ROLES["Last-over commentator"], temperature)

Path("daily/day02_results.md").write_text("\n".join(results), encoding="utf-8")
print("Saved to daily/day02_results.md")