# AI Research Agent

An autonomous research agent built with **Python**, **LangGraph**, a **search API** (Tavily, with DuckDuckGo fallback) and an **LLM** (Anthropic Claude by default, OpenAI optional).

Give it a question; it plans searches, gathers sources, reflects on what's missing, loops if needed, and writes a cited Markdown report.

## How it works

```
START → plan → search → summarize → reflect ─┬─(gaps & iterations left)→ search
                                             └─(sufficient / limit hit)→ report → END
```

| Node | What it does |
|------|--------------|
| `plan` | LLM breaks the question into 2–4 search queries |
| `search` | Runs queries via Tavily/DuckDuckGo, dedupes URLs |
| `summarize` | LLM extracts source-linked facts from new results |
| `reflect` | LLM decides if notes are enough or proposes follow-up queries |
| `report` | LLM writes the final cited report |

## Setup

```bash
git clone <your-repo-url> && cd ai-research-agent
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install -e .
cp .env.example .env   # add your API keys
```

## Usage

```bash
research-agent "What are the latest advances in solid-state batteries?"
research-agent "Compare LangGraph and CrewAI" -n 4 -o reports/compare.md
```

Reports are saved to `reports/`.

## Configuration

See `.env.example`. Switch to OpenAI with `LLM_PROVIDER=openai` and `LLM_MODEL=<model>`.

## Tests

```bash
pytest
```

## Project layout

```
src/research_agent/
  config.py   state.py   llm.py   tools.py   nodes.py   graph.py   cli.py
tests/
```

## Roadmap

- Page fetching/full-text extraction beyond search snippets
- Parallel query execution
- Streaming progress and LangSmith tracing
- Human-in-the-loop approval of the plan

## License

MIT
