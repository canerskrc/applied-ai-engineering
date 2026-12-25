# Roadmap

This is planned work, not release functionality.

## Stabilize the baseline

- Add harder relevance judgments and answerability labels, review error cases by hand.
- Add model-backed opt-in evaluations with versioned prompts and fixed comparison sets.
- Add semantic retrieval and a separately tested reranker using optional dependencies.
- Add more skill examples validated in specific compatible clients.

## Expand cases

Cover manufacturing scheduling with queues and yield, document extraction with labeled fields, and controlled research review. Keep each case small enough to run independently.

## Operational depth

Add tracing adapters, persisted state, authenticated scope derivation, concurrency-safe rate limiting and approval binding. Each should include negative tests.

## Contributions

Contributions that improve reproducibility, expose limitations or fix a failing fixture take priority over increasing the number of examples.
