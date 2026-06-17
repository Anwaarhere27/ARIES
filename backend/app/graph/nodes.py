from app.graph.state import InterviewState
from app.agents.interviewer_agent import generate_interview_question


def initialize_interview_node(state: InterviewState) -> InterviewState:
    state["interview_stage"] = "introduction"
    state["difficulty_level"] = "easy"
    state["question_count"] = 0
    state["max_questions"] = state.get("max_questions", 5)
    state["current_question"] = None
    state["candidate_answer"] = None
    state["latest_evaluation"] = None
    state["next_question_guidance"] = None
    state["final_report"] = None
    state["is_complete"] = False

    return state


def generate_question_node(state: InterviewState) -> InterviewState:
    question_count = state.get("question_count", 0) + 1
    state["question_count"] = question_count

    question = generate_interview_question(state)

    state["current_question"] = question

    state["conversation_history"].append(
        {
            "role": "interviewer",
            "content": question,
            "question_number": question_count,
        }
    )

    return state


def evaluate_answer_node(state: InterviewState) -> InterviewState:
    from app.agents.evaluator_agent import evaluate_candidate_answer

    evaluation = evaluate_candidate_answer(state)

    state["latest_evaluation"] = evaluation
    state["evaluations"].append(evaluation)
    state["next_question_guidance"] = evaluation.get(
        "next_question_guidance",
        "Ask a relevant technical follow-up."
    )
    state["difficulty_level"] = evaluation.get(
        "difficulty_recommendation",
        state.get("difficulty_level", "medium")
    )

    return state


def decide_next_step_node(state: InterviewState) -> InterviewState:
    question_count = state["question_count"]
    max_questions = state["max_questions"]

    latest_eval = state.get("latest_evaluation") or {}
    score = latest_eval.get("score", 5)

    if score >= 8:
        state["difficulty_level"] = "hard"
    elif score >= 6:
        state["difficulty_level"] = "medium"
    else:
        state["difficulty_level"] = "easy"

    if question_count >= max_questions:
        state["interview_stage"] = "completed"
        state["is_complete"] = True
        return state

    if question_count == 1:
        state["interview_stage"] = "resume_deep_dive"
    elif question_count == 2:
        state["interview_stage"] = "technical_core"
    elif question_count == 3:
        state["interview_stage"] = "scenario_based"
    elif question_count == 4:
        state["interview_stage"] = "system_design"
    else:
        state["interview_stage"] = "closing"

    state["is_complete"] = False
    return state


def generate_final_report_node(state: InterviewState) -> InterviewState:
    from app.agents.report_agent import generate_candidate_report

    report = generate_candidate_report(state)

    report["conversation_history"] = state["conversation_history"]
    report["evaluations"] = state["evaluations"]

    state["final_report"] = report
    return state