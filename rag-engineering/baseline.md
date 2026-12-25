# Lexical baseline

Start with a cheap word-overlap or BM25 baseline; save document IDs, retrieval parameters and labels. Only add embeddings when misses justify them.

## Verify

Run python -m benchmarks.run. Compare recall and nDCG for both lexical methods on the same gold labels.

[Related implementation or experiment](../aae/retrieval.py)
