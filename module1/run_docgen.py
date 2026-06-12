"""Run the Module 1 report-generation agent from the command line.

Usage:  python run_docgen.py "your topic here"
"""

import asyncio
import sys
from pathlib import Path

from dotenv import load_dotenv

# Load API keys BEFORE importing the agent (docgen_agent reads them at import time)
load_dotenv(Path(__file__).resolve().parents[1] / "secrets.env")

from docgen_agent import agent  # noqa: E402


async def main(topic: str):
    state = {"messages": [{"role": "user", "content": topic}]}
    state = await agent.ainvoke(state)
    report = state["messages"][-1].content
    print(report)
    out = Path(__file__).parent / "report.md"
    out.write_text(report, encoding="utf-8")
    print(f"\n--- Report also saved to {out} ---")


if __name__ == "__main__":
    topic = " ".join(sys.argv[1:]) or (
        "Write a short report on the current state of renewable energy adoption worldwide."
    )
    asyncio.run(main(topic))
