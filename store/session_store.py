"""
store/session_store.py

In-memory session store — a simple dict mapping session_id
to an InterviewState object.

⚠️  This is intentionally kept simple for development and
    demos. Sessions are lost on server restart.

To make it production-ready, replace this dict with Redis:

    import redis, pickle
    r = redis.Redis()

    def get(sid): return pickle.loads(r.get(sid))
    def set(sid, state): r.setex(sid, 3600, pickle.dumps(state))

The rest of the codebase only calls sessions.get() and
sessions[sid] = state, so the swap is a one-file change.
"""

from agent.state import InterviewState

# Global session registry
# key   : session_id (str UUID)
# value : InterviewState dataclass instance
sessions: dict[str, InterviewState] = {}
