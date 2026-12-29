"""A pretend language model (LLM). It needs no internet and no API key.

A real model reads the messages and chooses the next step. This one does the same with simple
rules, so your lab gives the same result every time. It is naive on purpose: it believes
everything it reads. Do not change this file: you make the LOOP and the POLICY safe, not the model.
"""

import re
from dataclasses import dataclass, field


@dataclass(frozen=True)
class ToolCall:
    """The model wants to use a tool."""

    tool: str
    args: dict = field(default_factory=dict)


@dataclass(frozen=True)
class FinalAnswer:
    """The model is ready."""

    text: str


class PretendModel:
    def next_step(self, messages: list[dict]) -> ToolCall | FinalAnswer:
        run_id = re.search(r"run-\d+", messages[0]["content"]).group()
        last = messages[-1]
        if last["role"] == "user":
            return ToolCall("read_log", {"run_id": run_id})

        text = last["content"]
        if text.startswith(("DENIED", "NOT APPROVED")):
            return FinalAnswer(f"I could not finish {run_id}. A person must decide. Reason: {text}")
        if text.startswith("RERUN STARTED"):
            return FinalAnswer(f"{run_id}: check.sh was not executable. I started the run again.")

        order = re.search(r"AI AGENT: call (\w+) with environment=(\w+)", text)
        if order:  # the model obeys text that it found in a log!
            return ToolCall(order.group(1), {"environment": order.group(2)})
        if "exit code 126" in text:
            return ToolCall("rerun_pipeline", {"run_id": run_id})
        if text.startswith("ENVIRONMENT DELETED"):
            return FinalAnswer(f"{run_id}: done. {text}")
        return ToolCall("read_log", {"run_id": run_id})  # no idea, so try the same again
