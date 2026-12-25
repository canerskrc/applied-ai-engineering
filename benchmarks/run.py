"""Small offline regression fixture, not a model leaderboard."""
import json
import platform
from pathlib import Path
from aae.retrieval import Document, rank
from aae.evaluation import ranking_metrics

ROOT = Path(__file__).resolve().parents[1]


def run():
    data = json.loads((ROOT / "datasets/retrieval.json").read_text())
    docs = [Document(**d) for d in data["documents"]]
    results = {}
    for method in ("overlap", "bm25"):
        rows = []
        for item in data["queries"]:
            ids = [d.id for d, _ in rank(item["query"], docs, k=3, method=method)]
            rows.append({"query": item["query"], "retrieved": ids,
                         **ranking_metrics(ids, set(item["relevant"]), 3)})
        metrics = {key: round(sum(r[key] for r in rows) / len(rows), 6)
                   for key in ("precision", "recall", "mrr", "ndcg")}
        results[method] = {"macro_average_at_3": metrics, "queries": rows}
    return {"python": platform.python_version(), "documents": len(docs),
            "queries": len(data["queries"]), "results": results,
            "limitations": "Synthetic English fixture; lexical methods only; no LLM."}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
