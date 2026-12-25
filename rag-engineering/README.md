# RAG engineering

Retrieval and generation are separate components with separate error surfaces. Treat RAG as a configured pipeline unless the task requires adaptive retrieval.

- [Lexical baseline](baseline.md) — Start with a cheap word-overlap or BM25 baseline; save document IDs, retrieval parameters and labels.
- [Chunk boundaries](chunking.md) — Fixed windows are reproducible but can split clauses.
- [Hybrid retrieval and reranking](hybrid-and-reranking.md) — Dense retrieval handles some vocabulary mismatch; lexical ranking preserves exact terms.
- [Grounded generation](grounding.md) — The answer must be constrained to accessible evidence.
- [Metadata and authorization](metadata-filters.md) — Filter by access scope, effective date and version before ranking.
