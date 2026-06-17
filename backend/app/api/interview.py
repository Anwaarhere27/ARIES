from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from pydantic import BaseModel

from app.schemas.interview_schema import (
    InterviewSetupRequest,
    InterviewSetupResponse,
)
from app.services.session_service import (
    create_interview_session,
    get_interview_session,
)
from app.services.interview_service import start_interview, submit_answer
from app.services.file_parser_services import extract_text_from_file

router = APIRouter(prefix="/interview", tags=["Interview"])


class SubmitAnswerRequest(BaseModel):
    answer: str


@router.post("/setup", response_model=InterviewSetupResponse)
def setup_interview(request: InterviewSetupRequest):
    session = create_interview_session(request.model_dump())

    return InterviewSetupResponse(
        session_id=session["session_id"],
        message="Interview session created successfully",
        candidate_name=session["candidate_name"],
        role_title=session["role_title"],
    )


@router.post("/setup/upload", response_model=InterviewSetupResponse)
async def setup_interview_with_files(
    candidate_name: str = Form(...),
    role_title: str = Form(...),
    experience_level: str = Form("mid-level"),
    interview_type: str = Form("technical"),
    resume_file: UploadFile = File(...),
    job_description_file: UploadFile = File(...),
):
    try:
        resume_text = await extract_text_from_file(resume_file)
        job_description = await extract_text_from_file(job_description_file)

        if len(resume_text.strip()) < 20:
            raise HTTPException(
                status_code=400,
                detail="Resume file does not contain enough text.",
            )

        if len(job_description.strip()) < 20:
            raise HTTPException(
                status_code=400,
                detail="Job description file does not contain enough text.",
            )

        session = create_interview_session(
            {
                "candidate_name": candidate_name,
                "role_title": role_title,
                "resume_text": resume_text,
                "job_description": job_description,
                "experience_level": experience_level,
                "interview_type": interview_type,
            }
        )

        return InterviewSetupResponse(
            session_id=session["session_id"],
            message="Interview session created successfully from uploaded files",
            candidate_name=session["candidate_name"],
            role_title=session["role_title"],
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{session_id}")
def get_interview(session_id: str):
    session = get_interview_session(session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Interview session not found")

    return session


@router.post("/{session_id}/start")
def start_interview_route(session_id: str):
    session = start_interview(session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Interview session not found")

    return {
        "session_id": session_id,
        "status": session["status"],
        "current_question": session["current_question"],
        "question_count": session["question_count"],
        "interview_stage": session["interview_stage"],
        "difficulty_level": session["difficulty_level"],
        "latest_evaluation": session["latest_evaluation"],
        "is_complete": session["is_complete"],
        "final_report": session["final_report"],
    }


@router.post("/{session_id}/answer")
def submit_answer_route(session_id: str, request: SubmitAnswerRequest):
    session = submit_answer(session_id, request.answer)

    if not session:
        raise HTTPException(status_code=404, detail="Interview session not found")

    return {
        "session_id": session_id,
        "status": session["status"],
        "current_question": session["current_question"],
        "question_count": session["question_count"],
        "interview_stage": session["interview_stage"],
        "difficulty_level": session["difficulty_level"],
        "latest_evaluation": session["latest_evaluation"],
        "is_complete": session["is_complete"],
        "final_report": session["final_report"],
    }