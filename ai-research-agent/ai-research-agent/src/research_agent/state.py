import operator
from typing import Annotated, TypedDict


class ResearchState(TypedDict, total=False):
    question: str
    queries: list[str]                          # queries for the current round
    new_results: list[dict]                     # results fetched this round
    results: Annotated[list[dict], operator.add]  # all results, accumulated
    notes: Annotated[list[str], operator.add]     # distilled findings, accumulated
    iteration: int
    max_iterations: int
    sufficient: bool
    report: str
