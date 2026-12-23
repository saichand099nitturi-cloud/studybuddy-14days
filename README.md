# StudyBuddy – 14 Days of AI Agents 🏏

My build log for the **14 Days of AI Agents** challenge by [Indian Data Club](https://www.indiandataclub.com/) and [Codebasics](https://codebasics.io/) (21 Dec 2026 – 3 Jan 2027).

## What StudyBuddy will become
StudyBuddy is an AI study assistant for **Microsoft Fabric**. Over 14 days it grows from a simple LLM call into a chatbot that remembers the conversation, creates flashcards and quizzes, answers questions from real Fabric documentation with sources (RAG), and finally runs as an AI agent. I'm a data engineer, so I'll look at every AI concept through a data engineering lens: pipelines, data quality and contracts.

## How I explain things
Every concept is explained with one running **cricket** analogy:
- the LLM is the **commentator**
- the AI agent is the **captain**
- tools are **DRS** and the analyst's laptop
- RAG is the **third umpire** checking replays

## Progress
| Day | Topic | Notes |
|---|---|---|
| 1 | What is an AI agent? AI vs ML vs DL vs GenAI | [day01](daily/day01.md) |
| 2 | Set up and make your first LLM call | [day02](daily/day02.md) |
| 3 | Open and closed models: Groq vs Ollama | [day03](daily/day03.md) |

## Repo layout
```
studybuddy-14days/
├── README.md
├── daily/        # one note per day (day01.md, day02.md, …)
└── data/         # public Fabric docs StudyBuddy will learn from (used from Day 8)
```
