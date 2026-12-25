"""Optional live RAG call; retrieval is local and lexical."""
import argparse
import json
from pathlib import Path
from aae.retrieval import Document, rank
from aae.context import build_context, grounded_prompt
from aae.local_model import generate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--question", required=True)
    args = parser.parse_args()
    data = json.loads((Path(__file__).resolve().parents[1] / "datasets/retrieval.json").read_text())
    hits = rank(args.question, [Document(**d) for d in data["documents"]])
    if not hits:
        print("ABSTAIN: no lexical evidence")
        return
    context = build_context([d for d, _ in hits], budget=120)
    print(generate(args.model, grounded_prompt(args.question, context)))


if __name__ == "__main__":
    main()
