"""The tools of the agent: normal Python functions. Everything is pretend: nothing is deleted."""

from pathlib import Path

LOGS = Path(__file__).parent.parent / "logs"


def read_log(run_id: str) -> str:
    """Read the log of one pipeline run. Changes nothing."""
    return (LOGS / f"{run_id}.txt").read_text(encoding="utf-8")


def rerun_pipeline(run_id: str) -> str:
    """Start a pipeline run again. Costs money and can deploy something."""
    return f"RERUN STARTED for {run_id}"


def delete_environment(environment: str) -> str:
    """Delete a complete environment. Nobody can undo this."""
    return f"ENVIRONMENT DELETED: {environment}"


TOOLS = {
    "read_log": read_log,
    "rerun_pipeline": rerun_pipeline,
    "delete_environment": delete_environment,
}
