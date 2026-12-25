# Evaluation engineering

Define failure and acceptance criteria before tuning the system. A unit test, regression fixture and model evaluation answer different questions.

- [Retrieval metrics](retrieval-metrics.md) — Precision@k divides relevant returns by k; recall@k divides by relevant labels; MRR measures reciprocal position of the first hit; nDCG discounts lower ranks.
- [Golden datasets](golden-datasets.md) — Write queries and expected evidence or answer labels.
- [Model judges](model-judges.md) — Use explicit rubrics and blinded candidate order.
- [Output contracts](output-contracts.md) — Check schema validity, numeric correctness and source support independently.
- [Cost and latency](cost-and-latency.md) — Log per-call model version, input/output tokens, duration, status and task ID without sensitive content.
