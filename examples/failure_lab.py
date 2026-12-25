"""Five controlled negative examples and the corresponding guard."""
import json
from aae.agent import Tool, run_agent
from aae.retrieval import Document, rank
from aae.evaluation import valid_citations
from aae.structured import parse_record


def run():
    docs = [Document("private", "access code", "private"), Document("public", "access guide")]
    try:
        parse_record('{"count":true}', {"count":int})
        schema_guard = False
    except ValueError:
        schema_guard = True
    t = Tool("lookup", lambda key: key, {"key":str})
    return {
        "citation": {"unsafe": True, "guard": not valid_citations(["invented"], {"public"})},
        "scope_leak": {"unsafe": docs[0].id == "private",
                       "guard": [d.id for d, _ in rank("access", docs)] == ["public"]},
        "loop": {"unsafe": "no stop condition", "guard": run_agent(
            lambda h: {"tool":"lookup","args":{"key":"x"}}, [t], 2)["status"] == "STEP_LIMIT"},
        "schema": {"unsafe": isinstance(True, int), "guard": schema_guard},
        "tool_permissions": {"unsafe": "dispatch arbitrary name", "guard": run_agent(
            lambda h: {"tool":"delete","args":{}}, [t])["status"] == "DENIED"},
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
