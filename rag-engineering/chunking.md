# Chunk boundaries

Fixed windows are reproducible but can split clauses. Semantic segmentation can preserve topic boundaries yet complicate comparisons. Keep IDs and source spans; tune overlap using recall and index size.

## Verify

Try chunks('one two three four five', 3, 1). Verify the second chunk begins at three and no duplicate terminal window is emitted.

[Related implementation or experiment](../aae/retrieval.py)
