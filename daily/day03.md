# Day 03 – Open and Closed Models: Groq vs Ollama

**Date:** 23 Dec 2026 · **Phase 1:** Kick start · **Challenge:** #14DaysOfAIAgents by Indian Data Club × Codebasics

> **The question for today:** Yesterday I phoned a commentator who sits in someone else's studio. Can a commentator like him sit in *my own room*, with no phone line at all?

Yes. Today I ran an LLM **on my own laptop**. Then I asked it, and two models on Groq, the same three questions.

```mermaid
flowchart TD
    Q["My Python code"] --> L["LangChain"]
    L -->|"internet + API key"| C["1. Closed model<br/>on its maker's service"]
    L -->|"internet + API key"| G["2. Open-weight model<br/>on Groq's servers"]
    L -->|"localhost, no key"| O["3. Open-weight model<br/>on my laptop, through Ollama"]
```

---

## Contents
1. [The story of the day](#1-the-story-of-the-day)
2. [Closed models](#2-closed-models)
3. [Open-weight models](#3-open-weight-models)
4. [Open-weight is not open source](#4-open-weight-is-not-open-source)
5. [Llama vs Ollama vs Groq](#5-llama-vs-ollama-vs-groq)
6. [Where does my text go?](#6-where-does-my-text-go)
7. [Rate limits and error 429](#7-rate-limits-and-error-429)
8. [Ollama, localhost and the port](#8-ollama-localhost-and-the-port)
9. [Will it fit? Quantization and memory](#9-will-it-fit-quantization-and-memory)
10. [How to choose a model](#10-how-to-choose-a-model)
11. [LangChain: change the model, keep the code](#11-langchain-change-the-model-keep-the-code)
12. [My experiments](#12-my-experiments)
13. [StudyBuddy today](#13-studybuddy-today)
14. [The whole day in one cricket table](#14-the-whole-day-in-one-cricket-table)
15. [Interview questions](#15-interview-questions)

---

## 1. The story of the day

I'm starting a small cricket channel and I need a commentator. I have three choices:

| Choice | In the story | In real life |
|---|---|---|
| **1** | **Harsha Bhogle**, tied to a broadcaster. I can call him there, but I can't take him home | A **closed model** |
| **2** | **Ajinkya Rahane**, newly available, sitting in a **rented studio** | An **open-weight model on Groq** |
| **3** | **Ajinkya Rahane**, sitting in **my own room** | An **open-weight model on Ollama** |

And **I am the captain**: the person, or the Python code, that asks the question.

Choices 2 and 3 can be the same commentator. Only the place changes. Most of today is about what changes when the place changes.

*(The names are only for the analogy.)*

---

## 2. Closed models

**What it is:** a model whose weights file is kept private by its maker. I can only send text to a service and get text back. Examples are the main GPT, Gemini and Claude models.

**Why it matters:** on Day 1, I learned that an LLM is a **weights file** plus a **run file**. With a closed model I never get the weights file, so I depend on the maker for access, price and how long the model stays available.

**🏏 Cricket:** Harsha is excellent, but he works through his broadcaster. I follow their price and their rules. If they stop offering him, I must find someone else.

**🔧 Data engineering lens:** a fully managed SaaS product. No servers for me to look after, but I can't look inside, and the vendor decides when a version ends.

| Good | Not so good |
|---|---|
| Often the strongest quality | Usually pay per use |
| Nothing to install, no hardware needed | My text leaves my computer |
| The provider maintains it | I depend on one vendor |

---

## 3. Open-weight models

**What it is:** a model whose weights file anyone can download and run, following its licence. Examples are Llama (Meta), GPT-OSS (OpenAI), Gemma (Google) and SmolLM2 (Hugging Face).

**Why it matters:** I choose where it runs: on Groq, on my company's servers or on my laptop. I can also train it further, because I have the file.

**🏏 Cricket:** the academy hands out a full copy of everything Rahane has learned. Any studio can host him, including mine.

**🔧 Data engineering lens:** a Parquet file. I can take it and choose the engine that reads it: Spark, DuckDB or Fabric.

In my Day 1 lab I downloaded SmolLM2 and opened its `model.safetensors`. That file is the weights, and it was possible only because the model is open-weight.

> [!WARNING]
> **Misconception I had:** "Closed models have fine-tuning and RLHF, and open ones don't." No. Both kinds can have them, and GPT-OSS was also trained this way. The difference is only: **can I get the weights file?**

> [!NOTE]
> "Open" or "closed" describes a **model**, not a company. OpenAI makes both kinds.

---

## 4. Open-weight is not open source

**What it is:** open-weight gives me the finished weights. Open source AI, as the [Open Source Initiative](https://opensource.org/ai/faq) defines it, also needs the training code, information about the training data, and terms that let anyone use, study, change and share it.

| What I get | Open-weight | Open source AI |
|---|---|---|
| Trained model (**weights**) | ✅ | ✅ |
| **Training code** | Often not | ✅ |
| **Details of the training data** | Often not | ✅ |

**Why it matters:** I have the Llama weights file, but I can't build Llama again from zero, because Meta didn't share all the data it was trained on.

**🏏 Cricket:** I have the trained commentator. I don't have the list of every match he watched, or his coach's daily plan. So I can use him and coach him further, but I can't produce another one from zero. An open source commentator is the state-level one who also tells you exactly how he trained.

**🔧 Data engineering lens:** I received the **gold table**, but not the pipeline code or the **bronze data**. I can query it. I can't rebuild it.

### The licence

**What it is:** the rules for using the model.

**Why it matters:** a company must read it **before** putting a model in a product, because it may have conditions.

**🏏 Cricket:** the commentator's contract. It may say, "Show the academy's name on screen."

| Model | Licence | In simple words |
|---|---|---|
| GPT-OSS | Apache 2.0 | A well-known, permissive licence |
| Llama 3.2 | Llama 3.2 Community License | Meta's own licence, with extra conditions. For example, a product built with it must display "Built with Llama" |

---

## 5. Llama vs Ollama vs Groq

These names are easy to mix up.

| Name | What it is | 🏏 Cricket |
|---|---|---|
| **Llama 3.2** | An open-weight **model** made by Meta | The commentator |
| **Ollama** | An **app** that downloads and runs models on my computer. Not made by Meta | The studio in my own room |
| **Groq** | A **company** that runs models on its own fast hardware | The rented studio |
| **GPT-OSS** | An open-weight **model** made by OpenAI | Another commentator |

**Why it matters:** the model and the place it runs are two separate choices. Yesterday GPT-OSS ran on Groq and I downloaded nothing. It is still open-weight, because its weights **can** be downloaded.

---

## 6. Where does my text go?

**What it is:** when I call a model, my text travels to wherever that model runs.

| Where the model runs | Where my text goes |
|---|---|
| Closed model, through its maker | To the maker's servers |
| GPT-OSS on Groq | To Groq's servers |
| Llama on Ollama, on my laptop | Stays on my laptop |

**Why it matters:** suppose a hospital says, "No patient details may leave our building." Using GPT-OSS on Groq breaks that rule, even though the model is open-weight. The hospital needs a model running on its own machines.

**🏏 Cricket:** the captain has a secret plan for the final. If he phones Rahane at the rented studio, the plan reaches someone else's building. If Rahane is sitting next to him, it never leaves the room.

**🔧 Data engineering lens:** the same question I ask about any data source: which systems and regions does this data pass through?

> [!WARNING]
> **Misconception:** "Open-weight means private." No. Privacy depends on **where the model runs**, not on whether its weights are open.

---

## 7. Rate limits and error 429

**What it is:** a rate limit is the most requests or tokens I can use in a period. If I cross it, Groq returns **error 429, Too Many Requests**.

**Why it matters:** a script that calls Groq 500 times very quickly will fail. The fix is to **wait a little and then try again**, not to keep calling.

**🏏 Cricket:** the rented studio takes calls from many channels, so each caller gets a fixed number of calls.

**🔧 Data engineering lens:** any API source with quotas. The pipeline needs a retry with a wait.

---

## 8. Ollama, localhost and the port

**What it is:** Ollama downloads models and runs them on my computer. It listens for requests at `http://localhost:11434`.

| Term | What it means | 🏏 Cricket |
|---|---|---|
| **`localhost`** | This same computer | The next door in my own house |
| **`11434`** | The port: the number that tells the request which program to reach | The number on that door |
| **No API key** | There's no outside account to check | I don't need a pass to enter my own room |

**Why it matters:** my Python code still sends a request, as on Day 2, but it never leaves the laptop. An API key isn't what makes a call possible. It proves **whose account** is calling, so that Groq can count my usage.

**🔧 Data engineering lens:** connecting to a SQL Server installed on my own laptop, instead of one in Azure.

### Commands I used

```powershell
setx OLLAMA_MODELS "E:\OllamaModels"             # keep the models on my E drive
& "E:\OllamaSetup.exe" /DIR="E:\Ollama"          # install the app on E
ollama pull llama3.2                             # download the model (2.0 GB)
ollama run llama3.2                              # talk to it; /bye to leave
```

`ollama pull llama3.2` in plain words: *"Studio, bring Llama 3.2 to my room."* It's the same idea as `docker pull`.

My first question to it was *"Who won the 2011 Cricket World Cup?"* It answered correctly: India beat Sri Lanka by 6 wickets. In my Day 1 lab, the much smaller SmolLM2 had said Germany.

---

## 9. Will it fit? Quantization and memory

**What it is:** a model is billions of numbers called weights, or **parameters**. Each number takes some **bits** of space. **Quantization** means storing each number with fewer bits, so the model gets smaller and loses a little quality.

> **size in GB ≈ billions of weights × bits per weight ÷ 8**

| Model | Sum | Size |
|---|---|---|
| SmolLM2 135M, 16 bits | 0.135 × 16 ÷ 8 | about 0.27 GB |
| Llama 3.2 3B, 16 bits | 3.2 × 16 ÷ 8 | about 6.4 GB |
| Llama 3.2 3B, 4 bits | 3.2 × 4 ÷ 8 | about 1.6 GB |
| An 8-billion model, 4 bits | 8 × 4 ÷ 8 | about 4 GB |

My real download was **2.0 GB**, a little over 1.6, because some weights are kept with more bits.

**Why it matters:** it tells me which models my laptop can run. GPT-OSS 120B has about 117 billion weights, far too many for my 16 GB laptop, so I use it on Groq.

**🏏 Cricket:** saving a full match video in lower quality so that it fits on my phone. I can still follow every ball, and I lose a few fine details.

**🔧 Data engineering lens:** changing a column from `DOUBLE` to a smaller type. It saves space and loses some precision.

### The error I hit

```
Error: 500 Internal Server Error: ... failed to allocate CPU_REPACK buffer
error loading model: unable to allocate CPU_REPACK buffer
```

**Disk space and memory are different things.** Downloading needs free **disk**. Running needs free **memory (RAM)**. The model was safely on my disk, but there wasn't enough free memory to load it. Having 16 GB is not the same as having 16 GB *free*. It worked on a later try. Closing other apps or restarting frees memory.

**🏏 Cricket:** Rahane had arrived, but my room was too full for him to sit down.

---

## 10. How to choose a model

| | Closed model | Open model on Groq | Open model on Ollama |
|---|---|---|---|
| **Quality** | Often the strongest | Strong, large models fit | Limited by my laptop |
| **Speed** | Usually good | Very fast | Depends on my laptop |
| **Cost** | Usually pay per use | Free plan with limits | No fee per use |
| **Privacy** | Text goes to the maker | Text goes to Groq | Stays with me |
| **Internet** | Needed | Needed | Only to download |
| **Context window** | Differs by model | [131,072 tokens for both GPT-OSS models](https://console.groq.com/docs/models) | Much smaller by default, to save memory |
| **Can it be withdrawn?** | Yes | Yes, from Groq | My downloaded copy stays |

**Context window** is how much text the model can read at one time. **🏏 Cricket:** how many overs the commentator can keep in his head.

**Why it matters:** no option is best for everything. It depends on the job.

| Job | My pick | Why | 🏏 Cricket |
|---|---|---|---|
| A weekend demo, fast and free | Open model on Groq | Quick, with a free plan | The daily highlights show: rented studio |
| Summarising salary letters | Open model on Ollama | The text must not leave | The private team meeting: my own room |
| Hard reasoning with public data | A strong closed model | Quality matters most | The World Cup final: pay for Harsha |

**🔧 Data engineering lens:** the managed or self-hosted question: cost, control and privacy.

---

## 11. LangChain: change the model, keep the code

**What it is:** a Python library that lets me call different models in nearly the same way.

| | Groq | Ollama |
|---|---|---|
| Package | `langchain-groq` | `langchain-ollama` |
| Choose the model | `ChatGroq(model="openai/gpt-oss-120b")` | `ChatOllama(model="llama3.2")` |
| API key | `GROQ_API_KEY` in `.env` | None |
| **Ask the question** | `llm.invoke(...)` | `llm.invoke(...)` |

**Why it matters:** the last row is the same. Only the line that chooses the model changes.

**🏏 Cricket:** the manager who speaks every commentator's language. I say the same words, and whether he phones the rented studio or knocks on my own door is his job.

**🔧 Data engineering lens:** change the linked service, not the pipeline.

### The LangChain family

| Name | Its job | 🏏 Cricket | 🔧 Data engineering |
|---|---|---|---|
| **langchain-core** | Shared basic parts, such as messages and `invoke` | The laws of the game | The common connector interface |
| **langchain** | Ready-made pieces for building LLM apps and agents | The coaching manual | The pipeline toolkit |
| **langchain-groq, langchain-ollama** | One adapter per provider | An interpreter for each commentator | One connector per source |
| **LangGraph** | Controls long, multi-step agent work | The captain's match plan | An orchestrator with checkpoints |
| **LangSmith** | Traces and tests what the app did | Ball-by-ball replay analysis | The monitoring page for pipeline runs |

I used the first three today. The other two matter later, when one call becomes many steps.

---

## 12. My experiments

### Experiment 1: the starter code, run twice

Code: [`day03_starter.py`](day03_starter.py)

```python
import time
from langchain_ollama import ChatOllama
from studybuddy.llm import get_llm

models = {"groq": get_llm(), "local": ChatOllama(model="llama3.2")}

for name, model in models.items():
    start = time.time()
    answer = model.invoke("What is generative AI? Answer in one line.").content
    print(f"{name}: {time.time() - start:.1f}s -> {answer}")
```

| Line | What it does |
|---|---|
| `models = {...}` | Two commentators, each with a name. `get_llm()` is my own function from Day 2 |
| `for name, model in ...` | Takes them one at a time |
| `start = time.time()` | Presses the stopwatch |
| `model.invoke(...).content` | Asks the question and keeps only the text. **Same line for both models** |
| `print(...)` | Shows the name, the seconds and the answer |

I run it from the main folder with `python -m daily.day03_starter`. The `-m` makes Python start from the main folder, so it can find both `daily` and `studybuddy`.

| | First run | Second run |
|---|---|---|
| Groq | 0.6 s | 0.7 s |
| My laptop | **76.0 s** | **2.7 s** |

**What I saw:** most of the 76 seconds was the model loading into memory. In the second run it was already there. **🏏** The first time, Rahane had to travel to my studio. The second time, he was already in his chair.

### Experiment 2: 3 prompts on 3 models

Code: [`day03_compare.py`](day03_compare.py) · Full answers: [`day03_results.md`](day03_results.md)

It's a loop inside a loop: for each prompt, ask every model. 3 × 3 = 9 answers, like a `CROSS JOIN`. I sent the local model one small message first, so that its loading time didn't count.

| Prompt | Model | Seconds | Quality (1–5) | What I noticed |
|---|---|---|---|---|
| **1. A fact:** what is a OneLake shortcut? | GPT-OSS 120B (Groq) | 0.7 | 4 | Correct, but didn't say that shortcuts can also [point outside OneLake](https://learn.microsoft.com/fabric/onelake/onelake-shortcuts) |
| | GPT-OSS 20B (Groq) | 0.7 | 4 | Same gap |
| | Llama 3.2 3B (laptop) | 5.3 | 2 | Didn't know it, but said so honestly |
| **2. Reasoning:** 48 runs needed from 24 balls, 10 scored in the next 6. Run rate now? | GPT-OSS 120B (Groq) | 0.8 | 5 | Correct: 12.67 per over |
| | GPT-OSS 20B (Groq) | 0.7 | 5 | Correct |
| | Llama 3.2 3B (laptop) | 11.5 | 1 | Wrong: 2.11 per over |
| **3. Following rules:** exactly 3 flashcards on Delta tables | GPT-OSS 120B (Groq) | 0.8 | 4 | Followed the rules, but the schema card was muddled |
| | GPT-OSS 20B (Groq) | 0.6 | 5 | Followed the rules, with better facts |
| | Llama 3.2 3B (laptop) | 6.6 | 2 | Three cards, but the facts were wrong |

### The mistake worth remembering

Llama did this:

- 48 − 10 = 38 runs left ✅
- 24 − 6 = 18 left ✅ but it called them **overs**. They are **balls** ❌
- 38 ÷ 18 = 2.11, reported as runs per *over*

2.11 is runs per **ball**. 18 balls is 3 overs, so the answer is 38 ÷ 3 = **12.67**. You can also check it as 2.11 × 6.

**The division was right and the unit was wrong**, and it was stated with full confidence.

**🔧 Data engineering lens:** a wrong unit doesn't crash a pipeline. It looks like a perfectly good number in the report. An LLM step needs checks, just like any other source.

### What I learned

- **Bigger isn't always better.** The 20B model did as well as the 120B one here. I need a model that is big enough for the job.
- **But too small has a cost.** The 3B model was weak on all three prompts.
- **Speed comes from the hardware as well as the model.** Groq runs on its own fast hardware, and my laptop doesn't have that.
- **This is a small test:** one run per prompt, with different models on different machines. It compares my real choices, not the models alone.

---

## 13. StudyBuddy today

**My choice for StudyBuddy:** GPT-OSS 120B on Groq. It answered in under a second, and I want the larger model for the harder tasks coming later. The laptop model is my offline option.

`get_llm()` in [`studybuddy/llm.py`](../studybuddy/llm.py) now chooses the model from one setting:

```python
def get_llm(temperature: float = 0.3):
    """Return StudyBuddy's chat model, chosen by LLM_PROVIDER in .env."""
    provider = os.getenv("LLM_PROVIDER", "groq")
    if provider == "groq":
        return ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)
    if provider == "ollama":
        return ChatOllama(model="llama3.2", temperature=temperature)
    raise ValueError(f"LLM_PROVIDER must be groq or ollama, not {provider}")
```

| Line | What it does |
|---|---|
| `os.getenv("LLM_PROVIDER", "groq")` | Reads the setting from `.env`. If it's missing, uses `groq` |
| The two `if` lines | Return the matching model |
| `raise ValueError` | Stops with a clear message if I misspell the setting |

In `.env`:

```
LLM_PROVIDER=groq
```

**Why it matters:** I change `groq` to `ollama`, and StudyBuddy answers from my laptop. No other file changes.

`LLM_PROVIDER` can go to GitHub in `.env.example`, because it's only a setting. The real `GROQ_API_KEY` can't, because it's a secret.

**🏏 Cricket:** changing one name on the team sheet. Nobody else in the show has to know.

**🔧 Data engineering lens:** an environment parameter, like one pipeline for dev and prod with a different connection.

---

## 14. The whole day in one cricket table

| Concept | What it actually is (one line) | 🏏 Cricket |
|---|---|---|
| Closed model | The weights are private; I use it through a service | Harsha Bhogle, tied to a broadcaster |
| Open-weight model | The weights can be downloaded and run anywhere | Ajinkya Rahane, newly available |
| Open source AI | Also shares the training code and data information | The commentator who also tells you how he trained |
| Weights file | The numbers the model learned | Everything the commentator has learned |
| Licence | The rules for using the model | His contract |
| Llama | Meta's family of open-weight models | A commentator |
| GPT-OSS | OpenAI's open-weight models | Another commentator |
| Groq | A company that runs models on its servers | The rented studio |
| Ollama | An app that runs models on my computer | The studio in my own room |
| `ollama pull` | Download a model | "Bring him to my room" |
| `localhost` | This same computer | The next door in my house |
| Port `11434` | Which program the request should reach | The number on that door |
| API key | Proves whose account is calling | The pass for the rented studio |
| Rate limit | The most I can use in a period | A fixed number of calls |
| Error 429 | Too many requests; wait and try again | "You've used up your calls, try later" |
| Parameters | The count of weights in a model | How much he can remember |
| Quantization | Fewer bits per weight, so a smaller model | The match video in lower quality |
| RAM | The memory needed while the model runs | Space in the room for him to sit |
| Context window | How much text it can read at one time | How many overs he keeps in his head |
| LangChain | One way to call many models | The manager who speaks every language |
| `invoke` | Make the call now | "Ask him this question" |
| LangGraph | Controls multi-step agent work | The captain's match plan |
| LangSmith | Traces and tests what the app did | Ball-by-ball replay analysis |
| `LLM_PROVIDER` | One setting that chooses the model | The name on the team sheet |

---

## 15. Interview questions

<details>
<summary><b>What is the difference between a closed and an open-weight model?</b></summary>

A closed model's weights are private, so I use it only through a service. An open-weight model's weights can be downloaded and run where I choose, under its licence.
</details>

<details>
<summary><b>Is open-weight the same as open source?</b></summary>

No. Open-weight gives the finished weights. Open source AI also needs the training code, information about the training data, and terms that let anyone use, study, change and share it.
</details>

<details>
<summary><b>Your company uses an open-weight model through a hosted API. Is the data private?</b></summary>

Not because the model is open. The text still goes to the host. Privacy depends on where the model runs and on the provider's terms.
</details>

<details>
<summary><b>When would you run a model locally instead of calling an API?</b></summary>

When data must stay on the machine, when there's no internet, or to avoid per-call fees and limits. The cost is a smaller model, my own hardware and my own maintenance.
</details>

<details>
<summary><b>What is quantization, and what do you give up?</b></summary>

Storing weights with fewer bits, such as 4 instead of 16. The model needs less disk and memory, and loses a little quality.
</details>

<details>
<summary><b>How do you estimate a model's size?</b></summary>

Billions of parameters × bits per weight ÷ 8 gives roughly the size in GB. Running it needs extra memory on top.
</details>

<details>
<summary><b>What does error 429 mean, and how do you handle it?</b></summary>

Too many requests: I crossed the rate limit. The code should wait and then retry.
</details>

<details>
<summary><b>How would you design code so that a model can be replaced easily?</b></summary>

Create the model in one place, such as `get_llm()`, choose it from a setting, and let everything else call that function. LangChain keeps the `invoke` call the same.
</details>

<details>
<summary><b>LangChain, LangGraph and LangSmith: what is each for?</b></summary>

LangChain gives building blocks and one interface for many models. LangGraph controls multi-step agent workflows. LangSmith traces, tests and monitors them.
</details>

---

## Resources
- [Groq: models](https://console.groq.com/docs/models) · [rate limits](https://console.groq.com/docs/rate-limits)
- [Ollama on Windows](https://docs.ollama.com/windows) · [Ollama FAQ](https://docs.ollama.com/faq)
- [LangChain: ChatOllama](https://docs.langchain.com/oss/integrations/chat/ollama)
- [Open Source Initiative: Open Source AI FAQ](https://opensource.org/ai/faq)
- [Microsoft: OneLake shortcuts](https://learn.microsoft.com/fabric/onelake/onelake-shortcuts)
