from langchain_core.messages import SystemMessage, HumanMessage

from app.llm.groq_client import get_groq_llm
from app.prompts.interviewer_prompt import INTERVIEWER_SYSTEM_PROMPT
from app.graph.state import InterviewState


def _format_conversation(state: InterviewState) -> str:
    history = state.get("conversation_history", [])

    if not history:
        return "No previous conversation yet."

    lines = []
    for item in history[-8:]:
        role = item.get("role", "unknown")
        content = item.get("content", "")
        question_number = item.get("question_number", "")
        lines.append(f"{role.upper()} Q{question_number}: {content}")

    return "\n".join(lines)


def _fallback_question(state: InterviewState) -> str:
    question_number = state.get("question_count", 0)

    if question_number <= 1:
        return (
            f"Hi {state['candidate_name']}, can you briefly walk me through your "
            f"experience related to the {state['role_title']} role?"
        )

    return (
        f"Based on your resume and the {state['role_title']} role, can you explain "
        f"one technical project you worked on, your exact role, and the impact it created?"
    )


def generate_interview_question(state: InterviewState) -> str:
    try:
        llm = get_groq_llm()

        latest_evaluation = state.get("latest_evaluation") or {}
        next_guidance = state.get("next_question_guidance") or "Start or continue the interview naturally."

        user_prompt = f"""
Candidate Name:
{state["candidate_name"]}

Role Title:
{state["role_title"]}

Experience Level:
{state["experience_level"]}

Interview Type:
{state["interview_type"]}

Resume:
{state["resume_text"]}

Job Description:
{state["job_description"]}

Question Number:
{state["question_count"]} of {state["max_questions"]}

Current Interview Stage:
{state["interview_stage"]}

Current Difficulty Level:
{state["difficulty_level"]}

Latest Evaluator Feedback:
{latest_evaluation}

Next Question Guidance:
{next_guidance}

Recent Conversation:
{_format_conversation(state)}

Generate the next best interview question.
"""

        response = llm.invoke(
            [
                SystemMessage(content=INTERVIEWER_SYSTEM_PROMPT),
                HumanMessage(content=user_prompt),
            ]
        )

        question = response.content.strip()

        if not question:
            return _fallback_question(state)

        return question

    except Exception as e:
        print(f"[Interviewer Agent Error] {e}")
        return _fallback_question(state)