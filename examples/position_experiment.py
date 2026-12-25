"""Optional live key-value position probe. Three observations, not a benchmark."""
import argparse
import json
from aae.local_model import generate


def build_prompt(position: int, count: int = 60) -> str:
    if not 0 <= position < count:
        raise ValueError("Invalid evidence position")
    records = [f"k{i:03d}=v{i:03d}" for i in range(count - 1)]
    records.insert(position, "target=blue-slate")
    return "Return only the value of target in these records.\n" + "\n".join(records)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    args = parser.parse_args()
    results = []
    for position in (0, 30, 59):
        answer = generate(args.model, build_prompt(position)).strip()
        results.append({"position": position, "answer": answer, "exact_match": answer == "blue-slate"})
    print(json.dumps({"model": args.model, "results": results}, indent=2))


if __name__ == "__main__":
    main()
