from typing import TypedDict, List, Dict, Any, Optional


class InterviewState(TypedDict):
    session_id: str

    candidate_name: str
    role_title: str
    resume_text: str
    job_description: str
    experience_level: str
    interview_type: str

    interview_stage: str
    difficulty_level: str
    question_count: int
    max_questions: int

    current_question: Optional[str]
    candidate_answer: Optional[str]

    conversation_history: List[Dict[str, Any]]
    evaluations: List[Dict[str, Any]]

    latest_evaluation: Optional[Dict[str, Any]]
    next_question_guidance: Optional[str]

    final_report: Optional[Dict[str, Any]]
    is_complete: bool