"""Run the RiskAnalyst agent.   Usage:  python run_risk.py"""

import asyncio
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / "secrets.env")

from risk_agent import agent  # noqa: E402


async def main():
    state = {"messages": [
        {"role": "user", "content": "Give me today's Bitcoin and gold risk report."}
    ]}
    state = await agent.ainvoke(state)
    print(state["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
