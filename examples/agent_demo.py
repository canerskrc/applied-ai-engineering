"""Scripted policy: demo of the runtime, not an LLM benchmark."""
import json
from aae.agent import Tool, run_agent


def policy(history):
    if not history:
        return {"tool": "capacity", "args": {"rate": 1500, "hours": 8}}
    return {"final": f"Capacity: {history[-1]['result']} kg"}


if __name__ == "__main__":
    print(json.dumps(run_agent(policy, [Tool("capacity", lambda rate, hours: rate * hours,
                                            {"rate": int, "hours": int})]), indent=2))
