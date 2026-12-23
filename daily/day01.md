# Day 01 – What is an AI Agent? AI vs ML vs DL vs GenAI
 
**Date:** 21 Dec 2026 · **Phase 1:** Kick start · **Challenge:** #14DaysOfAIAgents by Indian Data Club × Codebasics
 
> **The question for today:** ChatGPT can *talk* about booking a ticket. An AI agent can *book* it. What is the difference, and what sits underneath both?
 
I explain every concept in this challenge with one running **cricket** analogy, and then look at it through a **data engineering lens**.
 
- The **LLM** is a *commentator* who has heard every commentary ever recorded.
- The **AI agent** is the *captain*, who has to act, over after over, to win the match.
 
---
 
## Contents
- [Day 01 – What is an AI Agent? AI vs ML vs DL vs GenAI](#day-01--what-is-an-ai-agent-ai-vs-ml-vs-dl-vs-genai)
  - [Contents](#contents)
  - [1. The four circles: AI ⊃ ML ⊃ DL ⊃ GenAI](#1-the-four-circles-ai--ml--dl--genai)
  - [2. What an LLM physically is: two files](#2-what-an-llm-physically-is-two-files)
  - [3. What an LLM does: next-token prediction](#3-what-an-llm-does-next-token-prediction)
  - [4. How LLMs are trained: three stages](#4-how-llms-are-trained-three-stages)
  - [5. Base model vs assistant model](#5-base-model-vs-assistant-model)
  - [6. Limits: context window and hallucination](#6-limits-context-window-and-hallucination)
    - [Context window = working memory](#context-window--working-memory)
    - [Hallucination = confident and wrong](#hallucination--confident-and-wrong)
    - [Karpathy's "LLM OS" analogy](#karpathys-llm-os-analogy)
  - [7. Chatbot vs AI agent](#7-chatbot-vs-ai-agent)
  - [8. Open vs closed models: a short history](#8-open-vs-closed-models-a-short-history)
  - [9. The whole day in one cricket table](#9-the-whole-day-in-one-cricket-table)
  - [10. Interview questions](#10-interview-questions)
  - [Resources](#resources)
 
---
 
## 1. The four circles: AI ⊃ ML ⊃ DL ⊃ GenAI
 
"AI" gets used for everything. The four circles show that each term is a more specific way of doing the one outside it.
 
| Circle | What it is | Cricket analogy | Two real examples |
|---|---|---|---|
| **Artificial Intelligence** | Any machine doing a task that needs intelligence, including fixed rules written by people | Team management's playbook: *"bowl yorkers in the death overs"*. A rule someone wrote | Chess engines, rule-based spam filters |
| **Machine Learning** | Learns patterns from data instead of hand-written rules. **Humans decide what to look at** (the features) | A coach studying past scorecards. You tell him *"check strike rate against spin"* and he finds the pattern | Credit scoring, product recommendations |
| **Deep Learning** | ML with large neural networks that **find the features by themselves** | A video-analysis system watching 10,000 hours of footage. It spots a batter's foot movement before a pull shot, a pattern nobody told it to look for | Face unlock, speech-to-text |
| **Generative AI** | Deep learning that **creates new content**: text, images, code | A commentator producing brand-new lines live, not reading a script | ChatGPT, image generators |
 
**AI agents sit on top of GenAI:** they use a GenAI model (an LLM) as their brain.
 
> [!TIP]
> **ML vs DL in one line:** in ML, the *coach* tells the system what to measure. In DL, the *video system* figures out what to measure by itself.
 
**🔧 Data engineering lens:** classic ML depends heavily on *feature engineering*, which is data engineering work: building the right columns. Deep learning moves that work from people to the model. That's why it needs far more data and compute.
 
> [!WARNING]
> **Misconception:** "AI = ChatGPT." No. ChatGPT is the innermost circle. A bank's fraud rules are AI too.
 
---
 
## 2. What an LLM physically is: two files
 
An LLM feels like magic. Physically it's a normal program plus a very large data file. Andrej Karpathy's example, Llama 2 70B:
 
1. **Parameters file**: about **140 GB** of numbers called *weights*. All of the model's "knowledge" lives here.
2. **Run file**: about **500 lines of C code** that does maths with those numbers.
 
**🏏 Cricket:** the weights are the commentator's *memory* of every match he ever heard. The run file is his *voice*: simple, and useless without the memory.
 
**What happens on a computer when it runs:**
 
| Computer part | Role when an LLM runs |
|---|---|
| Storage | Holds the weights file |
| RAM | The whole weights file is loaded into memory (bigger model, more RAM) |
| CPU / GPU | Billions of multiplications for every single token, which is why answers appear word by word |
| Operating system | Runs the small run file like any other app |
 
**🔧 Data engineering lens:** think of the weights as a huge, read-only, compressed table. Karpathy describes about **10 TB** of internet text squeezed into about **140 GB**: a *lossy* compression. It stores patterns, not documents.
 
> [!WARNING]
> **Misconception:** "The model stores the internet and looks things up." No. It stores *patterns*, which is exactly why it can be wrong.
 
---
 
## 3. What an LLM does: next-token prediction
 
An LLM has one job: given some text, predict the most likely **next token**. Add it to the text, then predict again.
 
- A **token** is a small piece of a word. "Cricket" may be 1 token; "unbelievable" may be 3.
- A long answer is just hundreds of next-token predictions in a row.
- The choice has some randomness (*sampling*), so the **same question asked twice can give different answers.**
 
**🏏 Cricket:** *"And that's gone all the way for…"* and the commentator says **"SIX"**. He doesn't know the future; he knows what usually comes next.
 
**🔧 Data engineering lens:** at every step the model outputs a probability for every token in its vocabulary (tens of thousands of tokens) and picks one. The same input can give different output. That's why you can't unit-test LLM output the way you test a SQL transformation, and why testing AI systems is a whole discipline.
 
---
 
## 4. How LLMs are trained: three stages
 
```mermaid
flowchart LR
    A["Internet text<br/>~10 TB"] -->|"Pre-training<br/>guess the next word"| B["Base model<br/>document completer"]
    B -->|"Fine-tuning<br/>~100K human Q&A examples"| C["Assistant model"]
    C -->|"RLHF<br/>humans pick the better answer"| D["Helpful assistant<br/>ChatGPT, Claude, Gemini"]
```
 
| Stage | What happens | 🏏 Cricket | 🔧 DE lens |
|---|---|---|---|
| **1. Pre-training** | Read a huge pile of internet text and guess the next word, billions of times. Very expensive: Karpathy cites about 6,000 GPUs, 12 days and $2M for Llama 2 70B | A kid listens to **20 years of commentary**. He can rattle off commentary but can't hold a conversation | **Bronze**: raw, huge, messy, unlabelled |
| **2. Fine-tuning** (instruction tuning) | Further training on about 100K high-quality question → answer conversations written by people | The kid is trained as a **post-match presenter** who answers questions properly | **Silver**: small, curated, high quality |
| **3. RLHF** (reinforcement learning from human feedback) | Humans compare two answers and pick the better one; the model learns those preferences | The **producer** hears two takes and keeps the better one | **Gold**: business rules and preferences on top |
 
> [!NOTE]
> **Pre-training gives knowledge. Fine-tuning and RLHF give behaviour.** Most of the cost is in pre-training; most of the "personality" comes after it.
 
---
 
## 5. Base model vs assistant model
 
A **base model** is what you get from pre-training alone. It is a **document completer**, not an assistant.
 
**🏏 Cricket:** ask the commentary-kid *"Who won the 2011 World Cup?"* He may carry on like a quiz show: *"…and who was Man of the Match? Who hit the winning six?"* He continues the *document*; he doesn't answer the *question*.
 
An **assistant model** (after fine-tuning and RLHF) answers properly: *"India won the 2011 World Cup."*
 
**🔧 Data engineering lens:** a base model is like bronze data. Everything is in there, but it isn't shaped for the business question. You wouldn't point a Power BI report at bronze, and you don't build a chatbot on a base model.
 
> [!WARNING]
> **Misconception:** "Any model can power an agent." In practice an agent needs an **assistant model that is good at tool calling**. Base models can't follow instructions reliably.
 
---
 
## 6. Limits: context window and hallucination
 
### Context window = working memory
- The maximum number of tokens a model can see in one go: your question, the conversation so far, and any documents you give it.
- Go past it and the oldest content drops out, or the request fails.
- **🏏 Cricket:** what the commentator can keep in his head about *this* match. Overs from three hours ago start fading, and after the match he forgets everything (a new chat starts fresh).
 
### Hallucination = confident and wrong
- The model produces **plausible** text, not **verified** facts.
- It's worst for very **recent** events (after training ended) and very **local or niche** facts (rarely seen in training).
- **🏏 Cricket:** the commentator confidently says *"his third century at this ground"*. It sounds right, and it's wrong.
 
### Karpathy's "LLM OS" analogy
| Normal computer | LLM world |
|---|---|
| CPU | The LLM itself |
| RAM | The context window |
| Peripherals | Tools: browser, calculator, code runner |
| Disk | Files and documents it can read (RAG, Days 8–11) |
 
**🔧 Data engineering lens:** hallucination is a **data quality problem in disguise**. The fix later in this challenge is RAG: give the model trusted documents at question time. That means *ingest → chunk → embed → store → retrieve*, which is a data pipeline. Bad documents in, confident wrong answers out.
 
---
 
## 7. Chatbot vs AI agent
 
| | Chatbot | AI agent |
|---|---|---|
| You give it | A question | A **goal** |
| It gives back | An answer | **Actions** taken until the goal is done |
| Who acts? | **You** | **The agent**, using tools |
| Shape | One question → one answer | A **loop**: think → act with a tool → observe → repeat |
| 🏏 Cricket | The **commentator** talks about the game | The **captain** reads the situation, changes the bowler, sets the field, takes DRS (a tool), sees the result, adjusts, every over, until the match is won |
 
**AI agent = Model (the brain) + Tools (the hands) + Orchestration (the loop) + a Goal**
 
```mermaid
flowchart LR
    G([Goal: book a ticket]) --> T[LLM thinks:<br/>what is the next step?]
    T --> A[Act: call a tool<br/>search / book / pay]
    A --> O[Observe the result]
    O -->|not done yet| T
    O -->|done| R([Report back])
```
 
> [!IMPORTANT]
> A chatbot and an agent can use the **same LLM**. The difference isn't the model. It's what the developer builds **around** it: tools plus a loop.
 
**🔧 Data engineering lens:** a Data Factory or Fabric pipeline runs activities in an order *you designed at build time*. An agent is a pipeline where the **LLM chooses the next activity at run time**, based on the previous activity's output. That makes agents powerful, and also harder to test, monitor and debug. That's where data engineering skills matter.
 
---
 
## 8. Open vs closed models: a short history
 
- **2019, GPT-2:** text generation that surprised people.
- **2020–2022, GPT-3 to ChatGPT:** fine-tuning and RLHF turned document completers into assistants.
- **Today, two camps:**
  - **Closed models** (you call them through an API; weights are not public): GPT, Gemini, Claude.
  - **Open-weight models** (you can download and run the weights yourself): Llama, Gemma, Mistral.
 
**🏏 Cricket:** a closed model is like hiring a star commentator through his agency. Great quality, but you pay per match and can't see how he prepares. An open model is like training your own commentator from a free academy. You control everything, but you need your own studio (hardware).
 
**🔧 Data engineering lens:** this is the same managed-vs-self-hosted decision as managed Databricks vs running your own Spark cluster: cost, control, data privacy and operations effort. (Day 3 goes deeper with Groq and Ollama.)
 
---
 
## 9. The whole day in one cricket table

| Concept | What it actually is (one line) | 🏏 Cricket |
|---|---|---|
| Artificial Intelligence | Any machine doing a task that normally needs human intelligence, including fixed rules written by people. | Team management with a rulebook |
| Machine Learning | Systems that learn patterns from data, where humans decide which features to look at. | A coach studying scorecards (you choose the stats) |
| Deep Learning | Machine learning with large neural networks that discover the features by themselves. | Video analysis finding patterns by itself |
| Neural network | Layers of connected maths functions whose weights are adjusted during training to recognise patterns. | The analyst's brain wiring that gets sharper with every match watched |
| Feature engineering | Choosing and building the input columns a model learns from. | Deciding which stats go on the coach's sheet |
| Generative AI | Deep learning that creates new content such as text, images or code. | A commentator creating new lines |
| Large Language Model (LLM) | A huge neural network trained on text to predict and generate language. | The commentator himself |
| Parameters / weights | The billions of learned numbers that hold everything the model knows. | The commentator's memory of all commentary heard |
| Run file | The small program that does the maths on the weights to produce text. | The commentator's voice |
| Token | A small piece of a word; the unit an LLM reads and writes. | One word of commentary at a time |
| Next-token prediction | The LLM's core job: predict the most likely next token, add it, repeat. | "…all the way for **SIX**" |
| Sampling | Picking the next token with some randomness, so the same question can get different answers. | Same moment, slightly different words each time |
| Pre-training | Training on huge amounts of internet text by guessing the next word, which creates a base model. | 20 years of listening |
| Base model | The output of pre-training: a document completer, not an assistant. | Answers a question with more quiz questions |
| Fine-tuning (instruction tuning) | Further training on high-quality question → answer examples so the model behaves like an assistant. | Trained as a post-match presenter |
| RLHF | Reinforcement Learning from Human Feedback: humans pick the better of two answers and the model learns those preferences. | The producer keeps the better take |
| Assistant model | A model after fine-tuning and RLHF that follows instructions and answers questions. | The finished post-match presenter |
| Context window | The maximum number of tokens a model can see in one request: its working memory. | What he remembers of *this* match |
| Hallucination | A confident answer that sounds right but is false, because the model generates plausible text, not verified facts. | A confident, wrong stat |
| LLM OS | Karpathy's analogy: the LLM is the CPU, the context window is RAM, tools are peripherals, documents are the disk. | The commentator is the brain of the whole broadcast setup |
| Closed model | A model whose weights are private; you use it only through the provider's API (GPT, Gemini, Claude). | Hiring a star commentator through his agency |
| Open-weight model | A model whose weights you can download and run yourself (Llama, Gemma, Mistral). | Training your own commentator from a free academy |
| Chatbot | An LLM app that takes a question and returns one answer; the user takes any action. | The commentator: talks |
| Tool | An external capability the model can call, such as search, a calculator, an API or a database. | DRS, the analyst's laptop |
| AI agent | An LLM that uses tools in a loop (think → act → observe → repeat) to reach a goal. | The captain: acts in a loop, uses DRS (tools), plays to win (goal) |
| Agent formula | Agent = Model (brain) + Tools (hands) + Orchestration (the loop) + Goal. | Captain + DRS + over-by-over decisions + winning the match |

---
 
## 10. Interview questions
 
<details>
<summary><b>What's the difference between machine learning and deep learning?</b></summary>
 
In ML, humans engineer the features the model uses. In deep learning, neural networks learn the features themselves from raw data, which needs far more data and compute.
</details>
 
<details>
<summary><b>What is a base model, and why can't you use it directly as a chatbot?</b></summary>
 
It's the output of pre-training alone. It continues documents instead of following instructions. Fine-tuning on question-answer pairs and RLHF turn it into an assistant.
</details>
 
<details>
<summary><b>Why do LLMs hallucinate?</b></summary>
 
They generate statistically plausible tokens, not verified facts. Rare, recent or local facts are weakly represented in the weights. RAG reduces this by supplying trusted context at question time.
</details>
 
<details>
<summary><b>Chatbot vs AI agent in one sentence?</b></summary>
 
A chatbot answers; an agent acts, looping through think → tool call → observe until a goal is met, using the same kind of LLM as its brain.
</details>
 
<details>
<summary><b>What is a context window, and why does it matter to a data engineer?</b></summary>
 
It's the model's token limit for one request. It decides how much data (history, documents) you can feed in, which is why RAG retrieves only the most relevant chunks instead of everything.
</details>
 
---
 
## Resources
- Andrej Karpathy – *Intro to Large Language Models* (YouTube)
- Google Cloud Skills Boost – *Introduction to Generative AI*
- DeepLearning.AI – *Generative AI for Everyone* (Andrew Ng)
 
**Next → Day 02:** the commentator gets a phone line. Calling an LLM from Python code.
 
