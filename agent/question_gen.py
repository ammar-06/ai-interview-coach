"""
agent/question_gen.py
"""

import json
import os
from google import genai
from agent.state import InterviewState

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_questions(state: InterviewState) -> list[dict]:
    prompt = f"""
You are an expert technical interviewer.

Job title: {state.job_title}
Seniority: {state.seniority}
Key skills: {", ".join(state.key_skills)}
Job description: {state.job_description[:800]}

Generate exactly 8 interview questions. Return ONLY a JSON array.
Each item must have:
  "question": <string>
  "type": one of "behavioural" | "technical" | "situational"

Mix all three types. Be specific to the role. No markdown, no explanation.
""".strip()

    response = _client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    cleaned = response.text.strip().strip("```json").strip("```").strip()
    return json.loads(cleaned)