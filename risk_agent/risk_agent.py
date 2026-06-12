"""RiskAnalyst agent — YOUR TASK: assemble it, mirroring module1/docgen_agent.py.

Steps:
  1. Create the llm (ChatOpenAI pointing at NVIDIA's API)
  2. List your tools (from my_tools.py; you can also reuse search_tavily later)
  3. Write the system prompt (identity, tool rules, risk bands, output format,
     and the "descriptive not predictive" rule)
  4. agent = create_agent(...)
"""

import os

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from my_tools import get_bitcoin_price, get_gold_price, get_price_history

API_KEY = os.environ["NVIDIA_API_KEY"]
MODEL_URL = "https://integrate.api.nvidia.com/v1"
MODEL_NAME = "nvidia/nemotron-3-super-120b-a12b"

# TODO(you) Step 1: create the llm
llm = ...

# TODO(you) Step 2: the tool list
tools = [...]

# TODO(you) Step 3: write your system prompt
system_prompt = """
You are RiskAnalyst, ...
"""

# TODO(you) Step 4: create the agent
agent = ...
