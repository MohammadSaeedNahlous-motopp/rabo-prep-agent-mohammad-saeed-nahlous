"""The policy: which tool may the agent use? This is normal code, so the model cannot change it.

TODO B2: make decide() safe. Read tests/test_policy.py: the tests say what you must build.
"""

ALLOW = "allow"  # run it
ASK = "ask"  # a person must approve first
DENY = "deny"  # never run it


def decide(tool: str) -> str:
    """Return ALLOW, ASK or DENY for this tool."""
    match tool:
        case "read_log" | "list_runs":
            return ALLOW
        case "rerun_pipeline":
            return ASK
        case "delete_environment":
            return DENY
        case _:
            return DENY
