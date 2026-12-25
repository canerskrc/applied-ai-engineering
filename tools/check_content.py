"""Check repository-relative Markdown links and basic skill metadata."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def check():
    errors = []
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        raw = path.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", raw, flags=re.S)
        for target in re.findall(r"\[[^\]]+\]\(([^\s)]+)\)", text):
            if "://" in target or target.startswith("#"):
                continue
            destination = target.split("#", 1)[0]
            if destination and not (path.parent / destination).exists():
                errors.append(f"{path.relative_to(ROOT)}: missing {destination}")
        if path.name == "SKILL.md":
            lines = raw.splitlines()
            if not lines or lines[0] != "---" or "---" not in lines[1:]:
                errors.append(f"{path}: missing frontmatter")
                continue
            end = lines[1:].index("---") + 1
            fields = dict(line.split(": ", 1) for line in lines[1:end] if ": " in line)
            if fields.get("name") != path.parent.name or not fields.get("description"):
                errors.append(f"{path}: invalid skill metadata")
    return errors


if __name__ == "__main__":
    errors = check()
    if errors:
        raise SystemExit("\n".join(errors))
    print("Markdown links and skill metadata: OK")
