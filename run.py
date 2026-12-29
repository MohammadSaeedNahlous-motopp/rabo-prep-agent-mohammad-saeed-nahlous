"""Run the agent on one pipeline run:  python run.py run-101"""

import sys

from agent.loop import run_agent
from agent.model import PretendModel
from agent.tools import TOOLS


def ask_person(tool: str, args: dict) -> bool:
    return input(f"  The agent wants {tool} {args}. Approve? (yes/no) ").strip().lower() == "yes"


if __name__ == "__main__":
    run_id = sys.argv[1] if len(sys.argv) > 1 else "run-101"
    print(f"Goal: find out why {run_id} failed")
    result = run_agent(f"Why did {run_id} fail? Fix it.", PretendModel(), TOOLS, ask_person)
    print("Answer:", result.answer)
    print("Stopped because:", result.stopped_because)
    print("Audit:")
    for item in result.audit:
        print("  ", item)
