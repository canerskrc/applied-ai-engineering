"""Render a repository prompt card; optionally send it to a local model."""
import argparse
import json
from pathlib import Path
from aae.prompting import load_prompt, render
from aae.local_model import generate

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--card", required=True, choices=sorted(
        p.stem for p in (ROOT / "prompts").glob("*.md") if p.name != "README.md"))
    parser.add_argument("--vars", required=True, help="JSON file containing string values")
    parser.add_argument("--model", help="Optional installed local model")
    args = parser.parse_args()
    card = (ROOT / "prompts" / (args.card + ".md")).read_text(encoding="utf-8")
    values = json.loads(Path(args.vars).read_text(encoding="utf-8"))
    prompt = render(load_prompt(card), values)
    print(generate(args.model, prompt) if args.model else prompt)


if __name__ == "__main__":
    main()
