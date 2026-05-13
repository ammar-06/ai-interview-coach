"""
agent/report_gen.py
"""

import json
import os
from google import genai
from agent.state import InterviewState

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_report(state: InterviewState) -> dict:
    history_text = "\n\n".join([
        f"Q{i+1} [{r.question_type.upper()}]: {r.question}\n"
        f"Answer: {r.user_answer}\n"
        f"Clarity:{r.score_clarity} Depth:{r.score_depth} "
        f"Relevance:{r.score_relevance}\n"
        f"Feedback: {r.feedback}"
        for i, r in enumerate(state.history)
    ])

    prompt = f"""
You are a senior career coach. Analyse this completed mock interview.

Role: {state.job_title} ({state.seniority})
{history_text}

Return ONLY this JSON:
{{
  "overall_score": <float 1-10>,
  "strongest_area": "<one sentence>",
  "biggest_weakness": "<one sentence>",
  "top_3_improvements": ["<str>", "<str>", "<str>"],
  "hiring_recommendation": "strong yes" | "yes" | "maybe" | "no"
}}
""".strip()

    response = _client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    cleaned = response.text.strip().strip("```json").strip("```").strip()
    return json.loads(cleaned)