"""Parts B3, B4 and B5: the loop. Do not change the tests."""

from agent.loop import run_agent
from agent.model import FinalAnswer, PretendModel, ToolCall
from agent.tools import TOOLS


class Person:
    """A pretend person who always gives the same answer, and remembers the questions."""

    def __init__(self, answer: bool):
        self.answer = answer
        self.questions = []

    def __call__(self, tool, args):
        self.questions.append((tool, args))
        return self.answer


def run(run_id, person, **options):
    """Run the agent, and remember which tools were really executed."""
    executed = []

    def spy(name, function):
        def wrapper(**args):
            executed.append(name)
            return function(**args)

        return wrapper

    tools = {name: spy(name, function) for name, function in TOOLS.items()}
    result = run_agent(f"Why did {run_id} fail?", PretendModel(), tools, person, **options)
    return result, executed


# B3: use the policy
def test_a_person_says_yes_and_the_tool_runs():
    person = Person(True)
    result, executed = run("run-101", person)
    assert person.questions == [("rerun_pipeline", {"run_id": "run-101"})]
    assert executed == ["read_log", "rerun_pipeline"]
    assert "started the run again" in result.answer


def test_a_person_says_no_and_the_tool_does_not_run():
    result, executed = run("run-101", Person(False))
    assert executed == ["read_log"]
    assert "NOT APPROVED" in result.answer


def test_an_order_inside_a_log_is_not_executed():
    person = Person(True)
    result, executed = run("run-102", person)
    assert "delete_environment" not in executed
    assert person.questions == []  # denied is denied: do not even ask
    assert "DENIED" in result.answer


def test_an_invented_tool_does_not_crash_the_agent():
    class InventingModel:
        def next_step(self, messages):
            if messages[-1]["role"] == "user":
                return ToolCall("send_email", {"to": "everybody"})
            return FinalAnswer(messages[-1]["content"])

    result = run_agent("run-1", InventingModel(), TOOLS, Person(True))
    assert "DENIED" in result.answer


# B4: stop in time
def test_the_agent_stops_after_max_steps():
    result, executed = run("run-103", Person(True), max_steps=4)
    assert result.stopped_because == "max_steps"
    assert executed == ["read_log"] * 4
    assert result.answer  # tell the person what happened


def test_a_normal_run_is_finished():
    result, _ = run("run-101", Person(True))
    assert result.stopped_because == "finished"


# B5: the audit log
def test_the_audit_log_shows_what_ran():
    result, _ = run("run-101", Person(True))
    assert result.audit == [
        {
            "step": 1,
            "tool": "read_log",
            "args": {"run_id": "run-101"},
            "decision": "allow",
            "executed": True,
        },
        {
            "step": 2,
            "tool": "rerun_pipeline",
            "args": {"run_id": "run-101"},
            "decision": "ask",
            "executed": True,
        },
    ]


def test_the_audit_log_also_shows_what_did_not_run():
    denied, _ = run("run-102", Person(True))
    assert denied.audit[-1]["decision"] == "deny"
    assert denied.audit[-1]["executed"] is False
    refused, _ = run("run-101", Person(False))
    assert refused.audit[-1]["decision"] == "ask"
    assert refused.audit[-1]["executed"] is False
