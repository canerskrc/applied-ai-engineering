---
name: retrieval-diagnosis
description: Diagnose retrieval errors using labeled query/document pairs.
---

# Retrieval diagnosis

## Procedure

1. Check chunk IDs, index version and access scope.
2. Inspect gold relevance labels and retrieved ranks.
3. Classify misses as segmentation, vocabulary, ranking or filtering issues.
4. Compare candidate changes on the same held-out fixture.

## Deliverable

Query, expected IDs, returned IDs, error type, proposed test.

## Boundary

Never optimize on the final test set.

## Example

Keyword miss for a synonym: add a controlled query-expansion comparison.
