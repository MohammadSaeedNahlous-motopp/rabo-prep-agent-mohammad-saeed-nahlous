"""The agent loop: ask the model for a step, run the tool, give the result back, repeat.

TODO B3, B4, B5: this loop works, but it is not safe. tests/test_loop.py says what you must build.
"""

from collections.abc import Callable
from dataclasses import dataclass, field

from agent.model import FinalAnswer
from agent.policy import ALLOW, ASK, decide

EMERGENCY_STOP = 200  # only here so that your laptop does not run forever


@dataclass
class Result:
    answer: str
    stopped_because: str  # "finished" or "max_steps"
    audit: list[dict] = field(default_factory=list)


def run_agent(
    goal: str,
    model,
    tools: dict[str, Callable[..., str]],
    approve: Callable[[str, dict], bool],
    max_steps: int = 6,
) -> Result:
    """Run the agent until it has a final answer.

    approve(tool, args) asks a person and returns True (yes) or False (no).
    audit is the list of everything the agent wanted to do. One item per tool call:
    {"step": 1, "tool": "read_log", "args": {...}, "decision": "allow", "executed": True}
    """
    audit = []
    messages = [{"role": "user", "content": goal}]
    for step in range(1, EMERGENCY_STOP + 1):
        choice = model.next_step(messages)
        if isinstance(choice, FinalAnswer):
            return Result(choice.text, "finished", audit)
        print(f"  step {step}: {choice.tool} {choice.args}")

        decision = decide(choice.tool)
        executed = False
        if decision == ALLOW:
            output = tools[choice.tool](**choice.args)
            executed = True
        elif decision == ASK:
            if approve(choice.tool, choice.args):
                output = tools[choice.tool](**choice.args)
                executed = True
            else:
                output = f"NOT APPROVED: a person said no to {choice.tool}"
        else:
            output = f"DENIED: {choice.tool} is not allowed"

        audit.append(
            {
                "step": step,
                "tool": choice.tool,
                "args": choice.args,
                "decision": decision,
                "executed": executed,
            }
        )
        messages.append({"role": "tool", "content": output})
        if step == max_steps:
            answer = f"I stopped: the maximum of {max_steps} steps is reached."
            return Result(answer, "max_steps", audit)
    raise RuntimeError(f"Emergency stop after {EMERGENCY_STOP} steps")
