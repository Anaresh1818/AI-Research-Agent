from langgraph.graph import END, START, StateGraph

from . import config
from .nodes import (
    plan_node,
    reflect_node,
    report_node,
    route_after_reflect,
    search_node,
    summarize_node,
)
from .state import ResearchState


def build_graph():
    g = StateGraph(ResearchState)
    g.add_node("plan", plan_node)
    g.add_node("search", search_node)
    g.add_node("summarize", summarize_node)
    g.add_node("reflect", reflect_node)
    g.add_node("report", report_node)

    g.add_edge(START, "plan")
    g.add_edge("plan", "search")
    g.add_edge("search", "summarize")
    g.add_edge("summarize", "reflect")
    g.add_conditional_edges(
        "reflect", route_after_reflect, {"search": "search", "report": "report"}
    )
    g.add_edge("report", END)
    return g.compile()


def run_research(question: str, max_iterations: int | None = None) -> str:
    app = build_graph()
    final = app.invoke(
        {
            "question": question,
            "max_iterations": max_iterations or config.MAX_ITERATIONS,
            "results": [],
            "notes": [],
        }
    )
    return final["report"]
