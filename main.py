"""
AI Interview Coach — FastAPI entry point.

Registers all routes and starts the application.
Run with: uvicorn main:app --reload
"""
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
load_dotenv()
from routes import session
app = FastAPI()


app = FastAPI(
    title="AI Interview Coach",
    description="Stateful multi-turn interview coach powered by Gemini 1.5 Flash.",
    version="1.0.0",
)

# Allow all origins for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register route groups
app.include_router(session.router, prefix="/session", tags=["Session"])


@app.get("/", tags=["Health"])
async def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "AI Interview Coach is running."}


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)