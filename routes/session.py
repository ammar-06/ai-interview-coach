"""
routes/session.py

All /session/* API endpoints:
  POST /session/start        — create session, generate questions
  POST /session/answer       — submit answer, get score + next Q
  GET  /session/report/{id}  — get final coaching report
  GET  /session/status/{id}  — check session progress
"""

import uuid
from fastapi import APIRouter, HTTPException

from models.schemas import StartRequest, AnswerRequest
from agent.state import InterviewState, QuestionResult
from agent.question_gen import generate_questions
from agent.evaluator import evaluate_answer
from agent.report_gen import generate_report
from store.session_store import sessions

router = APIRouter()


@router.post("/start", summary="Start a new interview session")
async def start_session(req: StartRequest):
    """
    Parse the job description, generate 8 typed questions via
    Gemini, store state, and return the first question.
    """
    sid = str(uuid.uuid4())
    state = InterviewState(
        session_id=sid,
        job_title=req.job_title,
        job_description=req.job_description,
        seniority=req.seniority or "mid-level",
        key_skills=req.key_skills or [],
    )
    raw = generate_questions(state)
    state.questions = [q["question"] for q in raw]
    state.question_types = [q["type"] for q in raw]
    state.status = "active"
    sessions[sid] = state

    return {
        "session_id": sid,
        "total_questions": len(state.questions),
        "first_question": state.questions[0],
        "question_type": state.question_types[0],
        "question_number": 1,
    }


@router.post("/answer", summary="Submit an answer and get feedback")
async def submit_answer(req: AnswerRequest):
    """
    Score the answer with Gemini, append to history, and return
    the next question — or signal completion on the last answer.
    """
    state = sessions.get(req.session_id)
    if not state:
        raise HTTPException(status_code=404, detail="Session not found.")
    if state.status != "active":
        raise HTTPException(status_code=400, detail="Session is not active.")

    idx = state.current_index
    scores = evaluate_answer(
        question=state.questions[idx],
        answer=req.answer,
        job_context=f"{state.job_title} — {state.seniority}",
    )
    state.history.append(QuestionResult(
        question=state.questions[idx],
        question_type=state.question_types[idx],
        user_answer=req.answer,
        **scores,
    ))
    state.current_index += 1

    if state.current_index >= len(state.questions):
        state.status = "complete"
        return {
            "feedback": scores["feedback"],
            "scores": scores,
            "status": "complete",
            "message": "Interview complete. Fetch your report at GET /session/report/{id}",
        }

    return {
        "feedback": scores["feedback"],
        "scores": scores,
        "status": "active",
        "next_question": state.questions[state.current_index],
        "question_type": state.question_types[state.current_index],
        "question_number": state.current_index + 1,
    }


@router.get("/report/{session_id}", summary="Get the final coaching report")
async def get_report(session_id: str):
    """
    Synthesise the full interview history into a coaching report
    via Gemini. Only available after all questions are answered.
    """
    state = sessions.get(session_id)
    if not state:
        raise HTTPException(status_code=404, detail="Session not found.")
    if state.status != "complete":
        raise HTTPException(status_code=400, detail="Interview not complete yet.")

    report = generate_report(state)
    return {"session_id": session_id, "job_title": state.job_title, **report}


@router.get("/status/{session_id}", summary="Check session progress")
async def get_status(session_id: str):
    """Return lightweight progress info without triggering a Gemini call."""
    state = sessions.get(session_id)
    if not state:
        raise HTTPException(status_code=404, detail="Session not found.")
    return {
        "session_id": session_id,
        "job_title": state.job_title,
        "status": state.status,
        "questions_answered": state.current_index,
        "total_questions": len(state.questions),
    }
