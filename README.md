# Agent lab: starter kit v1.0

Motopp module G3, Agentic AI. The assignment is in `g3-agentic-ai-v1.0.pdf`.

Install (Python 3.11 or higher):

    python -m venv .venv
    .venv\Scripts\Activate.ps1        # Windows PowerShell. macOS/Linux: source .venv/bin/activate
    python -m pip install -e ".[dev]"

Use:

    python run.py run-101             # run the agent on one pipeline run (also run-102, run-103)
    pytest tests/test_policy.py       # part B2
    pytest tests/test_loop.py         # parts B3, B4, B5
    pytest                            # everything
    ruff check .

Everything in this lab is pretend: no internet, no API key, and nothing is really deleted.
