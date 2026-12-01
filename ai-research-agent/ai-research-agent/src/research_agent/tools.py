"""Search layer: Tavily when a key is set, DuckDuckGo otherwise."""
from . import config


def _tavily(query: str, n: int) -> list[dict]:
    from tavily import TavilyClient

    client = TavilyClient(api_key=config.TAVILY_API_KEY)
    resp = client.search(query=query, max_results=n)
    return [
        {"title": r["title"], "url": r["url"], "content": r["content"]}
        for r in resp.get("results", [])
    ]


def _ddg(query: str, n: int) -> list[dict]:
    from ddgs import DDGS

    return [
        {"title": r["title"], "url": r["href"], "content": r["body"]}
        for r in DDGS().text(query, max_results=n)
    ]


def search(query: str, n: int | None = None) -> list[dict]:
    n = n or config.RESULTS_PER_QUERY
    try:
        return _tavily(query, n) if config.TAVILY_API_KEY else _ddg(query, n)
    except Exception as exc:  # keep the agent alive if one search fails
        print(f"[search] failed for {query!r}: {exc}")
        return []
