import json
from langchain_core.messages import SystemMessage, HumanMessage

from app.llm.groq_client import get_groq_llm
from app.prompts.evaluator_prompt import EVALUATOR_SYSTEM_PROMPT
from app.graph.state import InterviewState


def _fallback_evaluation(state: InterviewState) -> dict:
    answer = state.get("candidate_answer") or ""

    if len(answer.strip()) < 30:
        score = 4
        summary = "The answer was too short and lacked technical depth."
        weaknesses = ["Too brief", "Limited technical explanation"]
        difficulty = "easy"
    else:
        score = 7
        summary = "The answer was reasonably clear but needs more technical depth."
        weaknesses = ["Could include more architecture, tradeoffs, and measurable impact"]
        difficulty = "medium"

    return {
        "question_number": state["question_count"],
        "score": score,
        "technical_accuracy": score,
        "depth": score,
        "communication": score,
        "confidence": score,
        "job_fit": score,
        "summary": summary,
        "strengths": ["Clear communication"],
        "weaknesses": weaknesses,
        "next_question_guidance": "Ask a more specific follow-up based on the candidate's previous answer.",
        "difficulty_recommendation": difficulty,
    }


def _safe_json_parse(text: str) -> dict:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}") + 1

        if start != -1 and end != -1:
            return json.loads(text[start:end])

        raise ValueError("Evaluator response was not valid JSON")


def evaluate_candidate_answer(state: InterviewState) -> dict:
    try:
        llm = get_groq_llm()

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
{state["question_count"]}

Current Question:
{state["current_question"]}

Candidate Answer:
{state["candidate_answer"]}

Evaluate the candidate answer now.
"""

        response = llm.invoke(
            [
                SystemMessage(content=EVALUATOR_SYSTEM_PROMPT),
                HumanMessage(content=user_prompt),
            ]
        )

        evaluation = _safe_json_parse(response.content.strip())
        evaluation["question_number"] = state["question_count"]

        return evaluation

    except Exception as e:
        print(f"[Evaluator Agent Error] {e}")
        return _fallback_evaluation(state)