from pydantic import BaseModel, Field
from typing import Optional


class InterviewSetupRequest(BaseModel):
    candidate_name: str = Field(..., min_length=2)
    role_title: str = Field(..., min_length=2)
    resume_text: str = Field(..., min_length=20)
    job_description: str = Field(..., min_length=20)
    experience_level: str = "mid-level"
    interview_type: str = "technical"


class InterviewSetupResponse(BaseModel):
    session_id: str
    message: str
    candidate_name: str
    role_title: str