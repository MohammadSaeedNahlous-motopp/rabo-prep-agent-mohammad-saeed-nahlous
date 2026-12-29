"""Tests for ai_code/weekly_report.py. Also written by the AI. They all pass..."""

from ai_code.weekly_report import failure_rate, latest_week, most_attempts

ROWS = [
    {"squad": "Payments", "week": "2026-W47", "attempts": 10, "failed": 2},
    {"squad": "Payments", "week": "2026-W48", "attempts": 10, "failed": 4},
    {"squad": "Loans", "week": "2026-W48", "attempts": 5, "failed": 0},
]


def test_failure_rate():
    assert failure_rate(ROWS, "Payments") == 0.3


def test_latest_week():
    assert latest_week(ROWS) == "2026-W48"


def test_most_attempts():
    assert most_attempts(ROWS, 1) == ["Payments"]
