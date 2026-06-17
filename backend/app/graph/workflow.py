from langgraph.graph import StateGraph, END

from app.graph.state import InterviewState
from app.graph.nodes import (
    initialize_interview_node,
    generate_question_node,
    evaluate_answer_node,
    decide_next_step_node,
    generate_final_report_node,
)


def should_continue(state: InterviewState) -> str:
    if state["is_complete"]:
        return "final_report"

    return "next_question"


def build_interview_graph():
    graph = StateGraph(InterviewState)

    graph.add_node("initialize", initialize_interview_node)
    graph.add_node("generate_question", generate_question_node)
    graph.add_node("evaluate_answer", evaluate_answer_node)
    graph.add_node("decide_next_step", decide_next_step_node)
    graph.add_node("generate_final_report", generate_final_report_node)

    graph.set_entry_point("initialize")

    graph.add_edge("initialize", "generate_question")
    graph.add_edge("generate_question", END)

    graph.add_edge("evaluate_answer", "decide_next_step")

    graph.add_conditional_edges(
        "decide_next_step",
        should_continue,
        {
            "next_question": "generate_question",
            "final_report": "generate_final_report",
        },
    )

    graph.add_edge("generate_final_report", END)

    return graph.compile()


interview_graph = build_interview_graph()