"""
models/schemas.py

Pydantic models for all FastAPI request and response bodies.
Pydantic validates incoming JSON automatically — if a required
field is missing or the wrong type, FastAPI returns a 422 error
with a clear message before any agent code runs.
"""

from pydantic import BaseModel, Field
from typing import Optional


# ── Request bodies ──────────────────────────────────────────

class StartRequest(BaseModel):
    """Body for POST /session/start"""
    job_title: str = Field(..., example="Senior Python Engineer")
    job_description: str = Field(..., example="We are looking for...")
    seniority: Optional[str] = Field("mid-level", example="senior")
    key_skills: Optional[list[str]] = Field(
        default_factory=list,
        example=["Python", "FastAPI", "PostgreSQL"]
    )


class AnswerRequest(BaseModel):
    """Body for POST /session/answer"""
    session_id: str = Field(..., example="abc123-uuid")
    answer: str = Field(..., example="I tackled this by first...")


# ── Response bodies ─────────────────────────────────────────

class StartResponse(BaseModel):
    session_id: str
    total_questions: int
    first_question: str
    question_type: str
    question_number: int


class AnswerResponse(BaseModel):
    feedback: str
    scores: dict
    status: str
    next_question: Optional[str] = None
    question_type: Optional[str] = None
    question_number: Optional[int] = None
    message: Optional[str] = None
