"""Binary-relevance ranking metrics and simple validation."""
from math import log2


def ranking_metrics(retrieved: list[str], relevant: set[str], k: int) -> dict[str, float]:
    if k < 1 or not relevant or len(set(retrieved)) != len(retrieved):
        raise ValueError("Need positive k, nonempty relevance labels and unique IDs")
    hits = [int(doc in relevant) for doc in retrieved[:k]]
    dcg = sum(hit / log2(i + 2) for i, hit in enumerate(hits))
    ideal = sum(1 / log2(i + 2) for i in range(min(k, len(relevant))))
    return {
        "precision": sum(hits) / k,
        "recall": sum(hits) / len(relevant),
        "mrr": next((1 / (i + 1) for i, hit in enumerate(hits) if hit), 0.0),
        "ndcg": dcg / ideal,
    }


def exact_match(predictions: list[str], references: list[str]) -> float:
    if not references or len(predictions) != len(references):
        raise ValueError("Equal, nonempty lists required")
    return sum(a.strip().casefold() == b.strip().casefold()
               for a, b in zip(predictions, references)) / len(references)


def valid_citations(citations: list[str], available: set[str]) -> bool:
    """Only checks IDs, not whether the cited passage supports the claim."""
    return bool(citations) and all(c in available for c in citations)
