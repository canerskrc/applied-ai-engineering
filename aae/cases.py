"""Deterministic baselines for synthetic cases. No real business decisions."""
from decimal import Decimal
from aae.retrieval import Document, rank
from aae.evaluation import valid_citations


def policy_lookup(question: str, records: list[dict], scope: str = "staff") -> dict:
    docs = [Document(r["id"], r["text"], r["scope"]) for r in records]
    hits = rank(question, docs, k=2, scope=scope)
    if not hits:
        return {"status": "ABSTAIN", "evidence": []}
    return {"status": "EVIDENCE_ONLY",
            "evidence": [{"id": d.id, "text": d.text} for d, _ in hits]}


def bottleneck(stages: list[dict], hours: float) -> dict:
    if not stages or not 0 < hours <= 24 or any(s["kg_per_hour"] <= 0 for s in stages):
        raise ValueError("Invalid capacity assumptions")
    limiting = min(stages, key=lambda s: s["kg_per_hour"])
    return {"stage": limiting["stage"], "capacity_kg": limiting["kg_per_hour"] * hours}


def compare_policies(left: dict, right: dict, required: list[str]) -> dict:
    result = {}
    for key in required:
        a, b = left.get(key), right.get(key)
        if a is None or b is None:
            status = "MISSING"
        elif key in {"deductible", "limit"} and (
            not left.get("currency") or left.get("currency") != right.get("currency")
        ):
            status = "INCOMPARABLE"
        else:
            status = "SAME" if a == b else "DIFFERENT"
        result[key] = {"left": a, "right": b, "status": status}
    return result


def budget_variance(rows: list[dict]) -> list[dict]:
    result = []
    for row in rows:
        planned = Decimal(str(row["planned"]))
        actual = Decimal(str(row["actual"]))
        result.append({"category": row["category"], "variance": str(actual - planned),
                       "variance_pct": None if planned == 0 else
                       str(((actual - planned) / planned * 100).quantize(Decimal("0.01")))})
    return result


def dataset_audit(rows: list[dict], key: str, required: list[str]) -> dict:
    ids = [r.get(key) for r in rows]
    present = [x for x in ids if x is not None and x != ""]
    return {"rows": len(rows), "duplicate_ids": len(present) - len(set(present)),
            "missing": {field: sum(r.get(field) is None or r.get(field) == "" for r in rows)
                        for field in required}}


def triage(logs: list[dict]) -> dict:
    flagged = [row["id"] for row in logs
               if row.get("status") == "error" or row.get("latency_ms", 0) >= 1000]
    return {"review": flagged, "status": "REVIEW_REQUIRED" if flagged else "NO_RULE_MATCH"}


def evidence_check(claim: dict, available: set[str]) -> bool:
    return valid_citations(claim["citations"], available)
