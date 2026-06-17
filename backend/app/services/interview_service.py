from app.graph.nodes import (
    initialize_interview_node,
    generate_question_node,
    evaluate_answer_node,
    decide_next_step_node,
    generate_final_report_node,
)
from app.services.session_service import get_interview_session, INTERVIEW_SESSIONS


def start_interview(session_id: str):
    session = get_interview_session(session_id)

    if not session:
        return None

    initial_state = {
        "session_id": session["session_id"],
        "candidate_name": session["candidate_name"],
        "role_title": session["role_title"],
        "resume_text": session["resume_text"],
        "job_description": session["job_description"],
        "experience_level": session["experience_level"],
        "interview_type": session["interview_type"],
        "interview_stage": "not_started",
        "difficulty_level": "easy",
        "question_count": 0,
        "max_questions": 6,
        "current_question": None,
        "candidate_answer": None,
        "conversation_history": [],
        "evaluations": [],
        "latest_evaluation": None,
        "next_question_guidance": None,
        "final_report": None,
        "is_complete": False,
    }

    state = initialize_interview_node(initial_state)
    state = generate_question_node(state)

    INTERVIEW_SESSIONS[session_id].update(state)
    INTERVIEW_SESSIONS[session_id]["status"] = "in_progress"

    return INTERVIEW_SESSIONS[session_id]


def submit_answer(session_id: str, answer: str):
    session = get_interview_session(session_id)

    if not session:
        return None

    session["candidate_answer"] = answer

    session["conversation_history"].append(
        {
            "role": "candidate",
            "content": answer,
            "question_number": session["question_count"],
        }
    )

    state = evaluate_answer_node(session)
    state = decide_next_step_node(state)

    if state["is_complete"]:
        state = generate_final_report_node(state)
        state["current_question"] = None
        INTERVIEW_SESSIONS[session_id]["status"] = "completed"
    else:
        state = generate_question_node(state)
        INTERVIEW_SESSIONS[session_id]["status"] = "in_progress"

    INTERVIEW_SESSIONS[session_id].update(state)

    return INTERVIEW_SESSIONS[session_id]