# Day 02 – Set Up and Make Your First LLM Call

**Date:** 22 Dec 2026 · **Phase 1:** Kick start · **Challenge:** #14DaysOfAIAgents by Indian Data Club × Codebasics

> **The question for today:** Yesterday the LLM was a commentator we could only watch. How does *our own program* talk to him?

Today the **commentator gets a phone line**. I didn't train a model. I **called** one that runs on someone else's servers, from my own Python code.

```mermaid
flowchart LR
    A["My Python code<br/>(StudyBuddy)"] -->|"LangChain<br/>request + API key"| B["Groq API"]
    B --> C["GPT-OSS 120B<br/>running on Groq's servers"]
    C -->|"response: reply text"| A
```

---

## Contents
1. [Calling an LLM is a web request](#1-calling-an-llm-is-a-web-request)
2. [The API key and the .env file](#2-the-api-key-and-the-env-file)
3. [Groq vs GPT-OSS vs LangChain](#3-groq-vs-gpt-oss-vs-langchain)
4. [System, human and AI messages](#4-system-human-and-ai-messages)
5. [Temperature and max tokens](#5-temperature-and-max-tokens)
6. [Virtual environment and requirements.txt](#6-virtual-environment-and-requirementstxt)
7. [My experiments](#7-my-experiments)
8. [StudyBuddy today](#8-studybuddy-today)
9. [The whole day in one cricket table](#9-the-whole-day-in-one-cricket-table)
10. [Interview questions](#10-interview-questions)

---

## 1. Calling an LLM is a web request

My code sends text over the internet, the model runs on someone else's computer, and text comes back. What I send is the **request**. What comes back is the **response**. The **API** is the connection between the two programs.

**🏏 Cricket:** the commentator sits in a box far away. I don't bring him home. I *phone the box*, ask, and he answers down the line.

**🔧 Data engineering lens:** it's the same as pulling from any REST API in Data Factory: endpoint, authentication, JSON in, JSON out. Like any API, it also has rate limits.

---

## 2. The API key and the .env file

The API key proves a call comes from my account. Anyone who has it can make calls as me.

| File | What it holds | Goes to GitHub? |
|---|---|---|
| `.env` | The real key | ❌ Never |
| `.env.example` | Only the name, `GROQ_API_KEY=` | ✅ Yes |
| `.gitignore` | The list of files Git must skip, including `.env` | ✅ Yes |

**🏏 Cricket:** the key is a *stadium pass*, `.env` is the *locker*, `.gitignore` is the rule *"never film my locker"*, and `.env.example` is the label saying *"pass goes here"*.

**🔧 Data engineering lens:** treat it like a database password. In production it belongs in a secrets manager such as Azure Key Vault, not in a notebook.

> [!TIP]
> `git check-ignore .env` prints `.env` if Git is ignoring the file. I ran it before my first call.

> [!WARNING]
> If a key reaches GitHub, deleting the file is not enough, because Git keeps the history. **Revoke the key and create a new one.**

---

## 3. Groq vs GPT-OSS vs LangChain

These three names are easy to mix up.

| Name | What it is | 🏏 Cricket |
|---|---|---|
| **GPT-OSS 120B** | The LLM: an open-weight model made by OpenAI | The commentator |
| **Groq** | The company whose servers run the model | The broadcaster who owns the commentary box |
| **LangChain** | A Python library that calls many providers in nearly the same way | The manager who speaks every commentator's language |

> [!WARNING]
> **Misconception:** "Groq is an LLM." No, it runs LLMs. **Grok** with a *k* is a different thing: a model from xAI.

**🔧 Data engineering lens:** LangChain is like Data Factory connectors. The source changes, the pattern stays. Moving to another provider mostly means changing the model line, its package and its key.

---

## 4. System, human and AI messages

| Message | Who writes it | 🏏 Cricket |
|---|---|---|
| **System** | The developer: role and rules | The producer's briefing before the match |
| **Human** | The person using the app | A viewer's question |
| **AI** | The LLM | The commentator's answer |

```python
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # opens the locker (.env) and reads the key

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)

reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines."),
])

print(reply.content)
```

`invoke` means "make the call now". `reply` is the AI message, and `.content` is the text inside it.

**🔧 Data engineering lens:** the system message is like pipeline configuration. I set it once and it shapes how every input is handled.

---

## 5. Temperature and max tokens

| Setting | What it controls | 🏏 Cricket |
|---|---|---|
| **Temperature** | How much the wording varies. 0 is steady, 1 is more varied | The calm commentator vs the flamboyant one |
| **Max tokens** | The most text the model may write in one reply. At the limit, the answer is cut off | His time on air |

**🔧 Data engineering lens:** if an LLM labels support tickets inside a pipeline, the same ticket should get the same label every run, so use temperature 0.

> [!WARNING]
> **Misconception:** "Temperature 0 means the answer is true." No. It means *steadier*. A calm commentator can still state a wrong fact calmly.

---

## 6. Virtual environment and requirements.txt

A virtual environment (`.venv`) is a folder with the Python packages for one project only, so two projects never clash over versions. `requirements.txt` lists those packages so anyone can rebuild the same setup.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

**🏏 Cricket:** every player has *his own kit bag*, and `requirements.txt` is the *packing list*. Share the list, not the bag.

**🔧 Data engineering lens:** the same idea as a Fabric Environment attached to a notebook.

---

## 7. My experiments

### My first LLM call

I asked for an explanation of an LLM in 3 short lines. The reply:

> - An LLM (Large Language Model) is a computer program that has read lots of text.
> - It learns patterns in language so it can predict and generate words like a human would.
> - You can talk to it, ask questions, or have it write things, and it replies based on what it has learned.

### Experiment 1: same question, three characters

**Question every time:** *"What is a data lakehouse? Answer in under 60 words."* Only the system message changed (temperature 0.3).

**👵 Indian grandmother**

> Imagine a big pot (the data lake) where you toss all the ingredients—raw data—without worrying about order. Then you have a spice rack (the data warehouse) where you neatly arrange and season them for recipes. A data lakehouse is a single pot with a built‑in spice rack, letting you store everything raw and also fetch neatly seasoned data quickly.

**😠 Grumpy data architect**

> A data lakehouse is a unified analytics platform that combines a data lake's low‑cost, schema‑on‑read storage with a data warehouse's ACID transactions, indexing, and SQL query engine. It lets you store raw files (Parquet, ORC, etc.) while providing the performance and governance of a traditional warehouse. (57 words)

**🎙️ Last-over commentator**

> Data lakehouse—think of a massive lake meeting a sturdy house! Wow! What a shot! It blends a data lake's raw, scalable storage with a data warehouse's structured, fast‑query engine. You get flexible, low‑cost storage plus ACID‑compliant analytics—all in one unified platform!

**What I saw:** the core idea is the same in all three: lake storage plus warehouse structure. The words, tone and level of detail changed completely, and only one line of my code was different.

**A small surprise:** the architect proudly added "(57 words)". The answer is actually **46 words**. The model stated a wrong number with full confidence, which is Day 1's hallucination lesson in my own output.

### Experiment 2: temperature 0 vs 1

Same question and same character (the commentator), two tries each.

| | How each try begins |
|---|---|
| **Temp 0, try 1** | "Ladies and gentlemen, the data lakehouse—it's the all‑rounder!" |
| **Temp 0, try 2** | "Whoa! Ladies and gentlemen, a data lakehouse is the ultimate hybrid" |
| **Temp 1, try 1** | "Here we go—data lakehouse, the powerhouse!" |
| **Temp 1, try 2** | "And we're into the final over—here comes the data lakehouse!" |

**What I saw:**
- At **0**, both tries had almost the same structure and shared phrases such as "massive, raw storage" and "structured, fast analytics". But they were **not identical**.
- At **1**, the tries differed more. One used a stadium image, and the other used bold text and emojis.
- So temperature 0 means **steadier, not guaranteed the same**. Two tries is a small sample, but one difference is enough to show it isn't a guarantee.

**🔧 Data engineering lens:** an LLM step in a pipeline can't be tested with "output must equal this exact text", even at temperature 0. Check the *shape* instead: is the label one of the allowed values, and are the required fields there?

---

## 8. StudyBuddy today

StudyBuddy got its first real piece: `get_llm()` in [`studybuddy/llm.py`](../studybuddy/llm.py).

```python
def get_llm(temperature: float = 0.3) -> ChatGroq:
    """Return StudyBuddy's chat model. Change the model here, and only here."""
    return ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)
```

**🔧 Data engineering lens:** define the connection once and reuse it everywhere, like a shared linked service. This matters in practice: `llama-3.3-70b-versatile`, a name used in many tutorials, was [shut down by Groq for free and developer accounts on 16 August 2026](https://console.groq.com/docs/deprecations). With `get_llm()`, that kind of change is a one-line fix.

---

## 9. The whole day in one cricket table

| Concept | What it actually is (one line) | 🏏 Cricket |
|---|---|---|
| API | A way for one program to talk to another, here over the internet | The phone line |
| Request / response | The text I send / the text that comes back | My question / his answer |
| API key | A secret that proves the call is from my account | Stadium pass |
| `.env` | A local file holding the real key | The locker |
| `.gitignore` | The list of files Git must not upload | "Never film my locker" |
| `.env.example` | The key's name without its value | The label on the locker |
| GPT-OSS 120B | The open-weight LLM that writes the answers | The commentator |
| Groq | The company whose servers run the LLM | The broadcaster |
| LangChain | A library that calls different providers in a similar way | The manager who speaks every language |
| System message | The developer's role and rules for the model | The producer's briefing |
| Human message | The user's question | The viewer's question |
| AI message | The model's reply | The commentator's answer |
| Temperature | How much the wording varies | Calm vs flamboyant commentator |
| Max tokens | The upper limit on reply length | Time on air |
| Virtual environment | Packages for one project only | Your own kit bag |
| `requirements.txt` | The list of packages the project needs | The packing list |

---

## 10. Interview questions

<details>
<summary><b>What happens when you "call" an LLM through an API?</b></summary>

My code sends an authenticated web request containing messages and settings. The provider's servers run the model and return the generated text.
</details>

<details>
<summary><b>An API key was pushed to GitHub. What do you do?</b></summary>

Revoke it immediately and create a new one. Deleting the file isn't enough because the key stays in Git history and may already be copied.
</details>

<details>
<summary><b>System message vs human message?</b></summary>

The system message is written by the developer and sets the role and rules. The human message is the user's actual input.
</details>

<details>
<summary><b>What temperature would you use in a data pipeline, and is it deterministic?</b></summary>

0 or close to it, for steadier output. It isn't guaranteed to be identical: my own two runs at 0 had different wording. So validate the output's structure and allowed values, not the exact text.
</details>

<details>
<summary><b>Why use LangChain instead of a provider's own library?</b></summary>

It gives a common interface across providers, so switching models needs few code changes. It also has building blocks for retrieval, tools and agents.
</details>

<details>
<summary><b>Why a virtual environment?</b></summary>

It isolates each project's packages so versions don't clash. With `requirements.txt`, others can rebuild the same setup.
</details>

---

## Resources
- [Groq docs: models](https://console.groq.com/docs/models)
- [Groq docs: deprecations](https://console.groq.com/docs/deprecations)

**Next → Day 03:** open and closed models. The broadcaster's studio (Groq) vs a commentator in my own home (Ollama).
