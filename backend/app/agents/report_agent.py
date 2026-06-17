import json
from langchain_core.messages import SystemMessage, HumanMessage

from app.llm.groq_client import get_groq_llm
from app.prompts.report_prompt import REPORT_SYSTEM_PROMPT
from app.graph.state import InterviewState


def _safe_json_parse(text: str) -> dict:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}") + 1

        if start != -1 and end != -1:
            return json.loads(text[start:end])

        raise ValueError("Report response was not valid JSON")


def _average_metric(evaluations: list, key: str) -> float:
    values = [item.get(key, 0) for item in evaluations if isinstance(item.get(key, 0), (int, float))]
    return round(sum(values) / len(values), 2) if values else 0


def _fallback_report(state: InterviewState) -> dict:
    evaluations = state.get("evaluations", [])
    avg_score = _average_metric(evaluations, "score")

    if avg_score >= 8:
        recommendation = "Strong Hire"
    elif avg_score >= 6.5:
        recommendation = "Proceed to Next Round"
    elif avg_score >= 5:
        recommendation = "Borderline"
    else:
        recommendation = "Reject"

    return {
        "candidate_name": state["candidate_name"],
        "role_title": state["role_title"],
        "overall_score": avg_score,
        "recommendation": recommendation,
        "summary": "Generated fallback report based on average interview scores.",
        "score_breakdown": {
            "technical_accuracy": _average_metric(evaluations, "technical_accuracy"),
            "depth": _average_metric(evaluations, "depth"),
            "communication": _average_metric(evaluations, "communication"),
            "confidence": _average_metric(evaluations, "confidence"),
            "job_fit": _average_metric(evaluations, "job_fit"),
        },
        "strengths": list({s for e in evaluations for s in e.get("strengths", [])}),
        "weaknesses": list({w for e in evaluations for w in e.get("weaknesses", [])}),
        "risk_flags": [],
        "recommended_next_round": "Human technical interview",
        "interviewer_notes": "Review transcript and evaluator scores before making final decision.",
    }


def generate_candidate_report(state: InterviewState) -> dict:
    try:
        llm = get_groq_llm()

        user_prompt = f"""
Candidate Name:
{state["candidate_name"]}

Role Title:
{state["role_title"]}

Resume:
{state["resume_text"]}

Job Description:
{state["job_description"]}

Conversation History:
{state["conversation_history"]}

Evaluations:
{state["evaluations"]}

Generate final interview report.
"""

        response = llm.invoke(
            [
                SystemMessage(content=REPORT_SYSTEM_PROMPT),
                HumanMessage(content=user_prompt),
            ]
        )

        report = _safe_json_parse(response.content.strip())
        return report

    except Exception as e:
        print(f"[Report Agent Error] {e}")
        return _fallback_report(state)