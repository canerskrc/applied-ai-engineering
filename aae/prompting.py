"""Load a prompt card and replace its named variables in one pass."""
import re

VARIABLE = re.compile(r"\{\{([a-z][a-z0-9_]*)\}\}")
PROMPT_BLOCK = re.compile(r"^## Prompt\s*\n+\x60\x60\x60text\n(.*?)\n\x60\x60\x60", re.M | re.S)


def load_prompt(markdown: str) -> str:
    match = PROMPT_BLOCK.search(markdown)
    if not match:
        raise ValueError("Prompt card must contain a fenced text block")
    return match.group(1)


def render(template: str, values: dict[str, str]) -> str:
    required = set(VARIABLE.findall(template))
    if required != set(values):
        missing, extra = required - set(values), set(values) - required
        raise ValueError(f"Missing variables: {sorted(missing)}; unexpected: {sorted(extra)}")
    if any(not isinstance(value, str) for value in values.values()):
        raise ValueError("Prompt variables must be strings")
    return VARIABLE.sub(lambda match: values[match.group(1)], template)
