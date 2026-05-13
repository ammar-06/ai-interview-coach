"""
tests/test_agent.py

Unit tests for the three Gemini agent modules.
These tests use monkeypatching to avoid real API calls —
they verify that each function correctly parses Gemini's
response and returns the expected structure.

Run with: pytest tests/
"""

import pytest
from unittest.mock import MagicMock, patch
from agent.state import InterviewState
from agent import question_gen, evaluator, report_gen


# ── Shared fixture ──────────────────────────────────────────

@pytest.fixture
def sample_state():
    return InterviewState(
        session_id="test-001",
        job_title="Python Engineer",
        job_description="Build backend APIs",
        seniority="mid-level",
        key_skills=["Python", "FastAPI"],
        questions=["Tell me about yourself."],
        question_types=["behavioural"],
        current_index=0,
        history=[],
        status="active",
    )


# ── question_gen ────────────────────────────────────────────

def test_generate_questions_returns_list(sample_state):
    fake_json = '[{"question": "Why Python?", "type": "technical"}]'
    mock_resp = MagicMock()
    mock_resp.text = fake_json

    with patch.object(question_gen._model, "generate_content", return_value=mock_resp):
        result = question_gen.generate_questions(sample_state)

    assert isinstance(result, list)
    assert result[0]["type"] == "technical"


# ── evaluator ───────────────────────────────────────────────

def test_evaluate_answer_returns_scores():
    fake_json = '{"score_clarity":8,"score_depth":7,"score_relevance":9,"feedback":"Good structure."}'
    mock_resp = MagicMock()
    mock_resp.text = fake_json

    with patch.object(evaluator._model, "generate_content", return_value=mock_resp):
        result = evaluator.evaluate_answer("Q", "A", "Python Engineer")

    assert result["score_clarity"] == 8
    assert "feedback" in result


# ── report_gen ──────────────────────────────────────────────

def test_generate_report_structure(sample_state):
    fake_json = """{
        "overall_score": 7.5,
        "strongest_area": "Technical clarity",
        "biggest_weakness": "Lack of examples",
        "top_3_improvements": ["Use STAR method", "Add metrics", "Practice conciseness"],
        "hiring_recommendation": "yes"
    }"""
    mock_resp = MagicMock()
    mock_resp.text = fake_json

    with patch.object(report_gen._model, "generate_content", return_value=mock_resp):
        result = report_gen.generate_report(sample_state)

    assert result["hiring_recommendation"] in ["strong yes", "yes", "maybe", "no"]
    assert len(result["top_3_improvements"]) == 3
