"""Lexical retrieval baseline. No embeddings or model calls."""
from collections import Counter
from dataclasses import dataclass
from math import log
import re
from typing import Iterable


@dataclass(frozen=True)
class Document:
    id: str
    text: str
    scope: str = "public"


def tokens(text: str) -> list[str]:
    return re.findall(r"\b\w+\b", text.lower())


def chunks(text: str, size: int = 80, overlap: int = 15) -> list[str]:
    if not 0 <= overlap < size:
        raise ValueError("Require 0 <= overlap < size")
    words = text.split()
    result = []
    for start in range(0, len(words), size - overlap):
        result.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
    return result


def rank(query: str, documents: Iterable[Document], k: int = 3,
         scope: str = "public", method: str = "bm25") -> list[tuple[Document, float]]:
    if k < 1 or method not in {"overlap", "bm25"}:
        raise ValueError("Invalid ranking settings")
    docs = [d for d in documents if d.scope == scope]
    if not docs:
        return []
    if len({d.id for d in docs}) != len(docs):
        raise ValueError("Document IDs must be unique")
    counts = [Counter(tokens(d.text)) for d in docs]
    lengths = [sum(c.values()) for c in counts]
    avgdl = sum(lengths) / len(lengths) or 1
    terms = set(tokens(query))
    scores = []
    for doc, tf, length in zip(docs, counts, lengths):
        score = 0.0
        for term in terms:
            if not tf[term]:
                continue
            if method == "overlap":
                score += 1
                continue
            df = sum(term in c for c in counts)
            idf = log(1 + (len(docs) - df + 0.5) / (df + 0.5))
            score += idf * tf[term] * 2.2 / (
                tf[term] + 1.2 * (0.25 + 0.75 * length / avgdl))
        if score > 0:
            scores.append((doc, score))
    return sorted(scores, key=lambda pair: (-pair[1], pair[0].id))[:k]


def reciprocal_rank_fusion(rankings: list[list[str]], constant: int = 60) -> list[str]:
    if constant < 1:
        raise ValueError("constant must be positive")
    scores: dict[str, float] = {}
    for ranking in rankings:
        if len(set(ranking)) != len(ranking):
            raise ValueError("Duplicate document in ranking")
        for position, doc_id in enumerate(ranking, 1):
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (constant + position)
    return sorted(scores, key=lambda key: (-scores[key], key))
