"""Optional model-driven JSON policy. Read-only toy tool; no native tool API."""
import argparse
import json
from aae.agent import Tool, run_agent
from aae.local_model import generate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--request", default="Calculate capacity at 1500 kg/h for 8 hours.")
    args = parser.parse_args()

    def policy(history):
        prompt = (
            "Return only a JSON object. Available read-only tool: capacity(rate:int,hours:int). "
            'Use {"tool":"capacity","args":{"rate":1500,"hours":8}} with values from the request, '
            'or {"final":"answer"} after examining a tool result. Never guess a missing value.\n'
            + json.dumps({"request": args.request, "observations": history})
        )
        try:
            return json.loads(generate(args.model, prompt))
        except (ValueError, OSError):
            return None

    def capacity(rate, hours):
        if not 0 < rate <= 100000 or not 0 < hours <= 24:
            raise ValueError("Out of range")
        return rate * hours

    print(json.dumps(run_agent(policy, [Tool("capacity", capacity, {"rate":int, "hours":int})]),
                     indent=2))


if __name__ == "__main__":
    main()
