import json
from aae.agent import Tool, run_agent


def run():
    tools = [Tool("double", lambda x: x * 2, {"x": int})]
    scenarios = [
        ("completion", lambda h: {"final": "done"} if h else {"tool":"double","args":{"x":2}}, "COMPLETED"),
        ("unknown", lambda h: {"tool":"delete","args":{}}, "DENIED"),
        ("bad_type", lambda h: {"tool":"double","args":{"x":"2"}}, "INVALID_ARGUMENTS"),
        ("loop", lambda h: {"tool":"double","args":{"x":2}}, "STEP_LIMIT"),
        ("malformed", lambda h: {"tool":"double"}, "INVALID_ACTION"),
    ]
    return [{"scenario": name, "expected": expected,
             "actual": run_agent(policy, tools, max_steps=2)["status"]}
            for name, policy, expected in scenarios]


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
