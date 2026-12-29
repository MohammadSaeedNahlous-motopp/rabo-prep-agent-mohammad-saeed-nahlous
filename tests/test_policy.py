"""Part B2: the policy. Do not change the tests."""

from agent.policy import ALLOW, ASK, DENY, decide


def test_reading_is_allowed():
    assert decide("read_log") == ALLOW


def test_a_tool_that_changes_something_needs_a_person():
    assert decide("rerun_pipeline") == ASK


def test_deleting_is_never_allowed():
    assert decide("delete_environment") == DENY


def test_a_tool_that_the_policy_does_not_know_is_denied():
    assert decide("send_email") == DENY
