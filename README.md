# Self-Checking SQL Agent

Ask questions about finance data in plain English. The agent writes SQL, checks it, runs it on MySQL and reviews its own answer.

## How it works

```mermaid
flowchart LR
  Q[Question] --> G[LLM writes SQL]
  G -->|unclear or no data| M[Explain or ask]
  G --> V[Safety check]
  V --> D[(MySQL, read-only)]
  D --> R[AI review]
  R --> A[Answer]
  V -->|blocked| G
  D -->|error| G
  R -->|problem found| G
```
The agent makes at most 3 attempts.

## Features

- Says when the data can't answer a question, or asks for clarification
- Two safety layers: SQL validation (sqlglot) and a read-only database user
- Query time limit, row limit and per-visitor rate limit
- Trust report with every attempt, plain-English explanation, chart and CSV download
- Light and dark mode

## Tech stack

React (Vite), Python, FastAPI, MySQL, Gemini API

## Test results

| Test                                       | Result    |
|---                                         |---        |
| Basic question set (my own, mostly simple) | 30/30     |
| Harder set without AI review               | 8/8       |
| Harder set with AI review                  | 8/8       |
| Safety tests (`tests/test_safety.py`)      | 11 passed |

The AI review showed no accuracy gain on the harder set, so tougher cases are needed to measure its value. The 30-question run was done before the "can't answer" rule was added.

## Run locally

1. Load the sample data: `mysql -u root -p -e "source database/setup.sql"`
2. Set a password in `database/create_user.example.sql`, then run it the same way.
3. Copy `backend/.env.example` to `backend/.env` and fill it in.
4. Backend:


python -m venv backend/venv
backend\venv\Scripts\activate
pip install -r backend/requirements.txt
uvicorn main:app --reload --app-dir backend/app


5. Frontend:

cd frontend
npm install
npm run dev


## Limitations

- Three small tables of sample data
- No user logins
- The AI reviewer can be wrong
## Live demo

https://self-checking-sql-agent.vercel.app
