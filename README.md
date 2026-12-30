# RiskAnalyst — an AI agent for Bitcoin & gold risk reports

RiskAnalyst is an AI agent that fetches live market data and produces a short,
methodology-fixed risk report comparing Bitcoin and gold. It is built with
LangChain on top of NVIDIA-hosted Nemotron, with a custom price-history tool
backed by the CoinGecko API.

The design goal: **descriptive, auditable analysis — never predictions.**
The agent reports what the data shows (ranges, volatility, % change), applies
one fixed risk classification, shows its calculations, and refuses to give
investment advice.

## Example output

> **Prices (30-day)**
>
> | Asset   | Current (USD) | Min (USD) | Max (USD) | % Change |
> |---------|---------------|-----------|-----------|----------|
> | Bitcoin | 63,082        | 59,353    | 81,700    | -22.1%   |
> | Gold    | 4,174         | 4,050     | 4,700     | -11.2%   |
>
> **Risk level (calculation: (max−min)/current)**
> - Bitcoin: (81,700 − 59,353) / 63,082 ≈ **35.4%** → **HIGH** (>15%)
> - Gold: (4,700 − 4,050) / 4,174 ≈ **15.6%** → **HIGH** (>15%)
>
> **Comparison**: Bitcoin shows a wider price swing (35.4% range) and a larger
> negative change than gold (15.6% range, −11.2%). Both assets exceed the
> HIGH-risk threshold, with Bitcoin's risk level notably higher.
>
> This is not financial advice.

Full report: [examples/report_2026-06-12.md](examples/report_2026-06-12.md)

## How it works

```
user request → agent (Nemotron via NVIDIA API)
                 │  decides it needs data
                 ▼
        get_price_history tool  ──►  CoinGecko API
                 │   (bitcoin directly; gold via PAX Gold,
                 │    a 1:1 gold-backed token)
                 ▼
        30-day summary: current / min / max / % change
                 │
                 ▼
        report: prices table, trend, risk bands, comparison
```

- **One generic tool** — `get_price_history(asset, days)` handles both assets;
  a `Literal["bitcoin", "gold"]` type hint tells the model the only valid inputs.
- **Risk methodology lives in the system prompt** and is fixed:
  range relative to current price → LOW < 5%, MEDIUM 5–15%, HIGH > 15%.
  The agent must show the calculation, making every report auditable.

## Why the system prompt matters (before/after)

The same code was first run with a one-line system prompt. The model produced a
fluent report that **invented market "drivers" it had no data for** (regulatory
news, USD strength), used its own ad-hoc risk methodology, and gave investment
advice ("investors may favor gold", stop-loss suggestions).

The final prompt fixes all of it with explicit rules:

| Rule in the prompt | What it prevents |
|---|---|
| Use only numbers returned by the tool | hallucinated causes and "drivers" |
| One fixed risk-band formula, calculation shown | inconsistent methodology between runs |
| No predictions, no trade recommendations | the model playing fortune teller |
| Under 300 words + disclaimer | rambling, unlabeled advice |

Same code, same model, same data — the behavior difference comes entirely from
the prompt.

## Design decisions and limitations

- **Descriptive, not predictive.** An LLM generates plausible text; it cannot
  forecast prices. The agent is deliberately restricted to analyzing what
  already happened.
- **Gold via PAX Gold (PAXG).** The free gold APIs provide no price history, so
  the tool uses PAXG, a token backed 1:1 by physical gold. It tracks spot gold
  closely but can trade at a small premium (typically <1%).
- **Fixed thresholds are a simplification.** The LOW/MEDIUM/HIGH bands use the
  30-day range relative to current price — simple and transparent, but not a
  substitute for proper volatility models (e.g., standard deviation of returns).
- **Boundary cases are visible by design.** Gold at 15.6% lands just over the
  HIGH threshold; because the calculation is shown, a reader can judge the
  label against the number.

## Run it yourself

```bash
git clone https://github.com/sibaheeomar/risk-analyst-agent.git
cd risk-analyst-agent
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp secrets.env.example secrets.env   # then add your free NVIDIA_API_KEY
                                     # from https://build.nvidia.com
cd risk_agent
python run_risk.py
```

The report prints to the terminal and is saved as `risk_agent/report.md`.

## Checking the reports

`risk_agent/eval.py` checks a saved report against the agent's rules (under
300 words, disclaimer included) and tests the LOW/MEDIUM/HIGH formula.
It needs no API key: `python risk_agent/eval.py`

It does not yet compare the labels in the report with the formula. That is the
next step. Built with help from Claude.

## Repository layout

```
risk_agent/          the RiskAnalyst agent
  my_tools.py          get_price_history tool (CoinGecko, async httpx)
  risk_agent.py        model + tools + system prompt assembly
  run_risk.py          entry point
  test_tools.py        standalone tool tests (no API key needed)
module1/             NVIDIA "Build an Agent" workshop files this project grew from
examples/            sample generated report
```

Built while working through NVIDIA's
[Build An Agent workshop](https://github.com/NVIDIA/workshop-build-an-agent)
(Module 1), then extended into an independent project.
