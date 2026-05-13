# API Reference

Base URL: `http://localhost:8000`
Interactive docs: `http://localhost:8000/docs`

---

## POST /session/start

Start a new interview session.

**Request body**
```json
{
  "job_title": "Senior Python Engineer",
  "job_description": "We are looking for...",
  "seniority": "senior",
  "key_skills": ["Python", "FastAPI", "PostgreSQL"]
}
```

**Response**
```json
{
  "session_id": "uuid-string",
  "total_questions": 8,
  "first_question": "Tell me about a time you...",
  "question_type": "behavioural",
  "question_number": 1
}
```

---

## POST /session/answer

Submit an answer and receive a score + next question.

**Request body**
```json
{
  "session_id": "uuid-string",
  "answer": "I tackled this by first..."
}
```

**Response (mid-session)**
```json
{
  "feedback": "Good structure, add specific metrics.",
  "scores": { "score_clarity": 8, "score_depth": 7, "score_relevance": 9 },
  "status": "active",
  "next_question": "How would you design...",
  "question_type": "technical",
  "question_number": 2
}
```

---

## GET /session/report/{session_id}

Get the final coaching report (only after all 8 answers).

**Response**
```json
{
  "overall_score": 7.5,
  "strongest_area": "Technical communication",
  "biggest_weakness": "Lacks quantified examples",
  "top_3_improvements": ["Use STAR method", "..."],
  "hiring_recommendation": "yes"
}
```

---

## GET /session/status/{session_id}

Check progress without triggering a Gemini call.
