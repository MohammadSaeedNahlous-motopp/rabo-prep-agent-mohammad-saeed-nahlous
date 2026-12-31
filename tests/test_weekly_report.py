from ai_code.weekly_report import failure_rate, latest_week, most_attempts

ROWS = [
    {"squad": "Payments", "week": "2026-W48", "attempts": 2, "failed": 2},
    {"squad": "Payments", "week": "2026-W52", "attempts": 10, "failed": 4},
    {"squad": "Zero", "week": "2026-W52", "attempts": 0, "failed": 0},
    {"squad": "Loans", "week": "2026-W52", "attempts": 5, "failed": 0},
    {"squad": "Loans", "week": "2026-W52", "attempts": 10, "failed": 2},
    {"squad": "Lands", "week": "2026-W52", "attempts": 5, "failed": 0},
    {"squad": "Lands", "week": "2026-W52", "attempts": 10, "failed": 2},
]


def test_failure_rate_r1():
    assert failure_rate(ROWS, "Payments") == 0.5


def test_failure_rate_r2():
    assert failure_rate(ROWS, "Zero") is None


def test_failure_rate_r3():
    assert failure_rate(ROWS, "Loans") == 0.2


def test_latest_week_r4():
    rows = [
        {
            "squad": "Payments",
            "week": "2027-W01",
            "attempts": 1,
            "failed": 0,
        },  # just after New Year
        {
            "squad": "Payments",
            "week": "2026-W52",
            "attempts": 1,
            "failed": 0,
        },  # just before New Year
    ]
    assert latest_week(rows) == "2027-W01"


def test_most_attempts_r5():
    assert most_attempts(ROWS, 3) == ["Payments", "Lands", "Loans"]
