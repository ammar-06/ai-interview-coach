"""
agent/state.py

Defines the InterviewState and QuestionResult dataclasses.
These are the core data structures carried across every turn
of the interview. The session store holds one InterviewState
per active session_id.
"""

from dataclasses import dataclass, field
from typing import Literal

# Valid question categories Gemini can assign
QuestionType = Literal["behavioural", "technical", "situational"]

# Valid session lifecycle states
SessionStatus = Literal["setup", "active", "complete"]


@dataclass
class QuestionResult:
    """Stores a single Q&A turn with scores and coaching feedback."""

    question: str
    question_type: QuestionType
    user_answer: str
    score_clarity: int      # 1–10: how clearly the answer was expressed
    score_depth: int        # 1–10: how thorough and insightful the answer was
    score_relevance: int    # 1–10: how well the answer addressed the question
    feedback: str           # one actionable coaching sentence from Gemini


@dataclass
class InterviewState:
    """Full state for one interview session — persists across all turns."""

    session_id: str
    job_title: str
    job_description: str
    seniority: str
    key_skills: list[str]

    questions: list[str] = field(default_factory=list)
    question_types: list[QuestionType] = field(default_factory=list)
    current_index: int = 0
    history: list[QuestionResult] = field(default_factory=list)
    status: SessionStatus = "setup"
