import uuid
from datetime import datetime, timezone
from typing import Dict, Any


INTERVIEW_SESSIONS: Dict[str, Dict[str, Any]] = {}


def create_interview_session(payload: Dict[str, Any]) -> Dict[str, Any]:
    session_id = str(uuid.uuid4())

    session_data = {
        "session_id": session_id,
        "candidate_name": payload["candidate_name"],
        "role_title": payload["role_title"],
        "resume_text": payload["resume_text"],
        "job_description": payload["job_description"],
        "experience_level": payload.get("experience_level", "mid-level"),
        "interview_type": payload.get("interview_type", "technical"),
        "status": "created",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "conversation_history": [],
        "evaluations": [],
        "final_report": None,
    }

    INTERVIEW_SESSIONS[session_id] = session_data
    return session_data


def get_interview_session(session_id: str) -> Dict[str, Any] | None:
    return INTERVIEW_SESSIONS.get(session_id)