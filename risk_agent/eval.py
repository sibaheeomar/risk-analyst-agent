"""Check that a RiskAnalyst report follows the rules."""

from pathlib import Path

REPORT = Path(__file__).resolve().parents[1] / "examples" / "report_2026-06-12.md"


def is_short_enough(report: str) -> bool:
    # True if the report has fewer than 300 words
    return len(report.split()) < 300


def has_disclaimer(report: str) -> bool:
    # True if the report contains "This is not financial advice"
    return "This is not financial advice" in report


def risk_label(current: float, low: float, high: float) -> str:
    # (high - low) / current:  under 5% LOW, 5% to 15% MEDIUM, over 15% HIGH
    swing = (high - low) / current
    if swing < 0.05:
        return "LOW"
    elif swing <= 0.15:
        return "MEDIUM"
    else:
        return "HIGH"


if __name__ == "__main__":
    text = REPORT.read_text(encoding="utf-8")
    print("Under 300 words:", "PASS" if is_short_enough(text) else "FAIL")
    print("Has disclaimer: ", "PASS" if has_disclaimer(text) else "FAIL")

    print("Bitcoin:", risk_label(63082, 59353, 81700))   # should be HIGH
    print("Gold:   ", risk_label(4174, 4050, 4700))      # should be HIGH
    print("Medium: ", risk_label(100, 95, 105))          # should be MEDIUM
    print("Low:    ", risk_label(100, 99, 101))          # should be LOW
