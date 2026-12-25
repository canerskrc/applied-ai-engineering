# Retrieval metrics

Precision@k divides relevant returns by k; recall@k divides by relevant labels; MRR measures reciprocal position of the first hit; nDCG discounts lower ranks. Metrics in this repo use binary relevance.

## Verify

For retrieved [b,a] and relevant {a}, k=2 gives precision .5, recall 1 and MRR .5.

[Related implementation or experiment](../aae/evaluation.py)
