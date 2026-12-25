"""Bounded tool execution; the policy may be a model or a scripted stub."""
from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class Tool:
    name: str
    fn: Callable[..., Any]
    fields: dict[str, type]

    def run(self, args: dict) -> Any:
        if type(args) is not dict or args.keys() != self.fields.keys():
            raise ValueError("Unexpected or missing arguments")
        if any(type(args[key]) is not kind for key, kind in self.fields.items()):
            raise ValueError("Argument type mismatch")
        return self.fn(**args)


def run_agent(policy: Callable[[list[dict]], dict], tools: list[Tool],
              max_steps: int = 4) -> dict:
    if max_steps < 1:
        raise ValueError("max_steps must be positive")
    allowed = {tool.name: tool for tool in tools}
    if len(allowed) != len(tools):
        raise ValueError("Duplicate tool name")
    history: list[dict] = []
    for _ in range(max_steps):
        try:
            action = policy(list(history))
        except Exception:
            return {"status": "POLICY_ERROR", "trace": history}
        if not isinstance(action, dict):
            return {"status": "INVALID_ACTION", "trace": history}
        if set(action) == {"final"} and isinstance(action["final"], str):
            return {"status": "COMPLETED", "answer": action["final"], "trace": history}
        if set(action) != {"tool", "args"} or not isinstance(action["tool"], str):
            return {"status": "INVALID_ACTION", "trace": history}
        tool = allowed.get(action["tool"])
        if tool is None:
            return {"status": "DENIED", "trace": history}
        try:
            result = tool.run(action["args"])
        except ValueError:
            return {"status": "INVALID_ARGUMENTS", "trace": history}
        except Exception:
            return {"status": "TOOL_ERROR", "trace": history}
        history.append({"tool": tool.name, "result": result})
    return {"status": "STEP_LIMIT", "trace": history}
