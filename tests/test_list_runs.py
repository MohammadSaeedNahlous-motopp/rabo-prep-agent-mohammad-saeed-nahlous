from agent import tools


# Return all the logs
def test_return_all_logs():
    assert tools.list_runs() == "run-101, run-102, run-103"
