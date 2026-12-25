# Hybrid retrieval and reranking

Dense retrieval handles some vocabulary mismatch; lexical ranking preserves exact terms. Fuse rank lists before reranking a limited candidate pool. This release includes RRF only, not a dense embedding or cross-encoder integration.

## Verify

Compare RRF against each component's top-k list using shared labels. Measure candidate recall before reranking; a reranker cannot recover a missing document.

[Related implementation or experiment](../patterns/retrieval-fusion.md)
