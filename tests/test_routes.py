"""
tests/test_routes.py

Integration tests for all FastAPI endpoints using
FastAPI's TestClient (which wraps httpx under the hood).

These tests mock all Gemini calls so no real API key
is needed to run the test suite.

Run with: pytest tests/
"""

import pytest
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

FAKE_QUESTIONS = [
    {"question": f"Question {i}", "type": "technical"}
    for i in range(8)
]

FAKE_SCORES = {
    "score_clarity": 8,
    "score_depth": 7,
    "score_relevance": 9,
    "feedback": "Good answer, add more examples.",
}

FAKE_REPORT = {
    "overall_score": 7.8,
    "strongest_area": "Communication",
    "biggest_weakness": "Depth",
    "top_3_improvements": ["Use STAR", "Be concise", "Add metrics"],
    "hiring_recommendation": "yes",
}


@pytest.fixture
def session_id():
    """Start a session and return its ID for downstream tests."""
    with patch("routes.session.generate_questions", return_value=FAKE_QUESTIONS):
        resp = client.post("/session/start", json={
            "job_title": "Python Engineer",
            "job_description": "Build APIs",
            "seniority": "mid-level",
            "key_skills": ["Python"],
        })
    assert resp.status_code == 200
    return resp.json()["session_id"]


def test_health_check():
    assert client.get("/").status_code == 200


def test_start_session(session_id):
    assert session_id is not None


def test_submit_answer(session_id):
    with patch("routes.session.evaluate_answer", return_value=FAKE_SCORES):
        resp = client.post("/session/answer", json={
            "session_id": session_id,
            "answer": "I built a REST API using FastAPI.",
        })
    assert resp.status_code == 200
    assert "feedback" in resp.json()


def test_status_endpoint(session_id):
    resp = client.get(f"/session/status/{session_id}")
    assert resp.status_code == 200
    assert resp.json()["status"] == "active"


def test_report_requires_completion(session_id):
    resp = client.get(f"/session/report/{session_id}")
    assert resp.status_code == 400
