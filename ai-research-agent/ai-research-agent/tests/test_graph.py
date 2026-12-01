from research_agent.nodes import route_after_reflect
from research_agent.graph import build_graph


def test_routing():
    assert route_after_reflect({"sufficient": True}) == "report"
    assert route_after_reflect({"sufficient": False}) == "search"


def test_graph_compiles():
    app = build_graph()
    assert {"plan", "search", "summarize", "reflect", "report"} <= set(
        app.get_graph().nodes
    )
