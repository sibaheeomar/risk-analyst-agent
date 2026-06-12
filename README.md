# Agent AI Learning Project

## Setup (one time)
1. Put your API keys in `secrets.env` (NVIDIA_API_KEY required; TAVILY_API_KEY for the docgen agent).
2. From this folder:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Step 1 — Run the workshop agent (Module 1)
```
cd module1
python run_docgen.py "Write a short report about electric vehicle adoption"
```
This confirms your environment and keys work. Report saved to `module1/report.md`.

## Step 2 — Build YOUR agent (RiskAnalyst)
Complete the `TODO(you)` sections, in this order:
1. `risk_agent/my_tools.py` — finish the two price tools
2. `risk_agent/risk_agent.py` — llm, tools list, system prompt, create_agent
3. Run it:
   ```
   cd risk_agent
   python run_risk.py
   ```

Reference: `module1/tools.py` and `module1/docgen_agent.py` show the exact same
patterns with the blanks filled in.
