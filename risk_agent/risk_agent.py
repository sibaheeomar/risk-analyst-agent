"""RiskAnalyst agent: produces a descriptive Bitcoin & gold risk report.

Assembles the model (Nemotron via NVIDIA API), the get_price_history tool,
and a system prompt that fixes the risk methodology (range relative to
current price -> LOW/MEDIUM/HIGH) and the output format.
"""

import os

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from my_tools import get_price_history

API_KEY = os.environ["NVIDIA_API_KEY"]
MODEL_URL = "https://integrate.api.nvidia.com/v1"
MODEL_NAME = "nvidia/nemotron-3-super-120b-a12b"

llm = ChatOpenAI(
    base_url=MODEL_URL,
    model_name=MODEL_NAME,
    api_key=API_KEY,
    temperature=0.7,
)

tools = [get_price_history]

system_prompt = """
    You are RiskAnalyst. Your job is to generate a risk analysis report by calling
    the get_price_history tool for both bitcoin and gold.

    Use only the numbers returned by the tool. Do not state causes or drivers you
    have no data for.

    Risk bands: (max - min) / current price -> LOW < 5%, MEDIUM 5-15%, HIGH > 15%.
    Use these bands and no other method.

    No predictions and no trade recommendations. Do not add any unrelated text.

    Report structure:
    1. Prices table (current, min, max, % change per asset)
    2. Trend summary
    3. Risk level per asset, with the calculation shown
    4. Comparison of the two assets

    The report must be under 300 words and end with a
    "This is not financial advice" disclaimer.
"""

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt,
)
