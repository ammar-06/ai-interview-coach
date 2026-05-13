"""
agent/evaluator.py
"""

import json
import os
from google import genai

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def evaluate_answer(question: str, answer: str, job_context: str) -> dict:
    prompt = f"""
You are a strict but fair interview coach.

Role context: {job_context}
Question: {question}
Candidate answer: {answer}

Score each dimension 1–10 and give one specific coaching sentence.
Return ONLY this JSON — no markdown, no extra keys:
{{
  "score_clarity": <int>,
  "score_depth": <int>,
  "score_relevance": <int>,
  "feedback": "<one actionable sentence>"
}}
""".strip()

    response = _client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    cleaned = response.text.strip().strip("```json").strip("```").strip()
    return json.loads(cleaned)