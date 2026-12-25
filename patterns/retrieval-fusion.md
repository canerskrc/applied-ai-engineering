# Retrieval fusion

Merge ranked lists when evidence comes from distinct rankers.

```text
query -> ranked lists -> reciprocal rank fusion -> top k
```

## Minimal implementation

```python
from aae.retrieval import reciprocal_rank_fusion
ids = reciprocal_rank_fusion([['a','b'], ['b','c']])
```

**Use:** Use when different retrievers recover complementary evidence.

**Trade-off:** Fusion can magnify correlated errors; the parameter is not universally optimal.

**Verify:** Measure recall and nDCG against each ranker. This example merges IDs, not vectors.

See the implementation in [aae](../aae/) and the suite in [tests](../tests/).
