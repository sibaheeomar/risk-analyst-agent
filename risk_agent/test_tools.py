"""Test the price tools standalone, without any agent or API keys.

Usage:  python test_tools.py
"""

import asyncio

from my_tools import get_price_history


async def main():
    print("--- get_price_history: bitcoin ---")
    result = await get_price_history.ainvoke({"asset": "bitcoin", "days": 30})
    print(result)

    print("\n--- get_price_history: gold ---")
    result = await get_price_history.ainvoke({"asset": "gold", "days": 30})
    print(result)

if __name__ == "__main__":
    asyncio.run(main())
