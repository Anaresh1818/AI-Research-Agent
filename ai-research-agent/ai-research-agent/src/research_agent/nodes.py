from pydantic import BaseModel, Field

from .llm import get_llm
from .state import ResearchState
from .tools import search


class Plan(BaseModel):
    queries: list[str] = Field(description="2-4 focused web search queries")


class Reflection(BaseModel):
    sufficient: bool = Field(description="True if notes fully answer the question")
    follow_up_queries: list[str] = Field(
        default_factory=list, description="Queries to fill remaining gaps"
    )


def plan_node(state: ResearchState) -> dict:
    llm = get_llm().with_structured_output(Plan)
    plan = llm.invoke(
        "Break this research question into 2-4 focused web search queries.\n"
        f"Question: {state['question']}"
    )
    return {"queries": plan.queries, "iteration": 0}


def search_node(state: ResearchState) -> dict:
    seen = {r["url"] for r in state.get("results", [])}
    fresh: list[dict] = []
    for q in state["queries"]:
        for r in search(q):
            if r["url"] not in seen:
                seen.add(r["url"])
                fresh.append(r)
    return {
        "new_results": fresh,
        "results": fresh,
        "iteration": state.get("iteration", 0) + 1,
    }


def summarize_node(state: ResearchState) -> dict:
    fresh = state.get("new_results", [])
    if not fresh:
        return {"notes": []}
    sources = "\n\n".join(
        f"[{r['url']}] {r['title']}\n{r['content']}" for r in fresh
    )
    msg = get_llm().invoke(
        f"Research question: {state['question']}\n\n"
        "Extract the facts from these sources that help answer the question. "
        "Write concise bullet points and keep the source URL next to each fact.\n\n"
        f"{sources}"
    )
    return {"notes": [msg.content]}


def reflect_node(state: ResearchState) -> dict:
    if state["iteration"] >= state["max_iterations"]:
        return {"sufficient": True}
    llm = get_llm().with_structured_output(Reflection)
    notes = "\n\n".join(state.get("notes", []))
    ref = llm.invoke(
        f"Question: {state['question']}\n\nNotes so far:\n{notes}\n\n"
        "Do the notes fully answer the question? If not, give 1-3 new search "
        "queries targeting what is missing."
    )
    if ref.sufficient or not ref.follow_up_queries:
        return {"sufficient": True}
    return {"sufficient": False, "queries": ref.follow_up_queries}


def report_node(state: ResearchState) -> dict:
    notes = "\n\n".join(state.get("notes", []))
    msg = get_llm().invoke(
        f"Write a well-structured Markdown research report answering:\n"
        f"{state['question']}\n\n"
        "Use only the notes below. Cite sources inline as [n] and end with a "
        "numbered Sources list of URLs. Flag any uncertainty or conflicts.\n\n"
        f"Notes:\n{notes}"
    )
    return {"report": msg.content}


def route_after_reflect(state: ResearchState) -> str:
    return "report" if state.get("sufficient") else "search"
