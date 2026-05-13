# Architecture

## Overview

The AI Interview Coach is a stateful multi-turn agentic API.
Each interview is a session — a persistent object that carries
all questions, answers, scores, and context across multiple
HTTP requests.

## Components

```
main.py               FastAPI app + middleware
routes/session.py     All /session/* endpoints
agent/state.py        InterviewState + QuestionResult dataclasses
agent/question_gen.py Gemini call → 8 typed questions
agent/evaluator.py    Gemini call → score + feedback per answer
agent/report_gen.py   Gemini call → final coaching report
models/schemas.py     Pydantic request/response validation
store/session_store.py In-memory session dict
```

## Session lifecycle

```
POST /session/start
  └─ Gemini generates 8 questions → stored in InterviewState

POST /session/answer  (repeat 8 times)
  └─ Gemini scores answer → appended to history → next Q returned

GET /session/report/{id}
  └─ Gemini reads full history → returns structured report
```

## State design

`InterviewState` is a Python dataclass held in memory.
It never touches a database — one dict maps `session_id → state`.

To add Redis persistence, replace `store/session_store.py`
with Redis get/set calls. No other file changes needed.

## Gemini model used

`gemini-1.5-flash` — free tier, fast, sufficient for structured
JSON generation. Swap to `gemini-1.5-pro` for richer answers.
