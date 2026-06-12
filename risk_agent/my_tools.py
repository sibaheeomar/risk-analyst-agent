"""Tools for the RiskAnalyst agent.

YOUR TASK: complete the two tools below. Follow the pattern from
module1/tools.py — the docstring and type hints become the tool
description the model reads.
"""

import httpx
from langchain_core.tools import tool
from typing import Literal

# Force IPv4: WSL often gets IPv6 DNS answers it cannot route, causing timeouts.
def _http_client() -> httpx.AsyncClient:
    transport = httpx.AsyncHTTPTransport(local_address="0.0.0.0")
    return httpx.AsyncClient(transport=transport, timeout=15)


# @tool(parse_docstring=True)
# async def get_bitcoin_price(days: int = 30) -> str:
#     """Get Bitcoin price history in USD from CoinGecko.

#     Args:
#         days: Number of past days of daily prices to fetch (1-90).

#     Returns:
#         A summary string: current price, min, max, and percent change.
#     """
#     url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
#     async with _http_client() as http:
#         r = await http.get(url, params={"vs_currency": "usd", "days": days})
#         r.raise_for_status()
#     prices = [p[1] for p in r.json()["prices"]]

#     first_price=prices[0]
#     last_price=prices[-1]
#     min_price=min(prices)
#     max_price=max(prices)
#     percentage_change=(last_price - first_price) / first_price * 100
#     return f"Bitcoin, last {days} days: current ${last_price:,.0f}, min ${min_price:,.0f}, max ${max_price:,.0f}, change {percentage_change:+.1f}%"


# @tool(parse_docstring=True)
# async def get_gold_price() -> str:
#     """Get the current gold price in USD per ounce.

#     Returns:
#         A string with the current gold price.
#     """
#     url = "https://api.gold-api.com/price/XAU"
#     async with _http_client() as http:
#         r = await http.get(url)
#         r.raise_for_status()
#     data = r.json()
#     return f"Gold, last price is ${data['price']:,.0f}"

@tool(parse_docstring=True)
async def get_price_history(asset: Literal["bitcoin", "gold"], days: int = 30) -> str:
    """Get price history in USD for an asset.

    Args:
        asset: Which asset to fetch. bitcoin - Bitcoin. gold - gold (via PAX Gold, 1:1 gold-backed).
        days: Number of past days of daily prices (1-90).
    ...
    """
    coin_id = "bitcoin" if asset == "bitcoin" else "pax-gold"
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
    # ... the rest is your existing code, with the asset name in the output string
    async with _http_client() as http:
        r = await http.get(url, params={"vs_currency": "usd", "days": days})
        r.raise_for_status()
    prices = [p[1] for p in r.json()["prices"]]
    first_price=prices[0]
    last_price=prices[-1]
    min_price=min(prices)
    max_price=max(prices)
    percentage_change=(last_price - first_price) / first_price * 100
    return f"{asset}, last {days} days: current ${last_price:,.0f}, min ${min_price:,.0f}, max ${max_price:,.0f}, change {percentage_change:+.1f}%"