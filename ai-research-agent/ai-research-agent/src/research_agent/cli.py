import argparse
import re
from pathlib import Path

from .graph import run_research


def main() -> None:
    p = argparse.ArgumentParser(description="AI Research Agent")
    p.add_argument("question", help="Research question")
    p.add_argument("-n", "--max-iterations", type=int, default=None)
    p.add_argument("-o", "--output", help="Write report to this file")
    args = p.parse_args()

    report = run_research(args.question, args.max_iterations)

    slug = re.sub(r"[^a-z0-9]+", "-", args.question.lower()).strip("-")[:50]
    out = Path(args.output or f"reports/{slug}.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(report, encoding="utf-8")
    print(report)
    print(f"\nSaved to {out}")


if __name__ == "__main__":
    main()
