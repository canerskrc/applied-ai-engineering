# Reproducible benchmarks

Run from the root with Python 3.10+.

```bash
python -m benchmarks.run
python -m benchmarks.agent_runtime
python -m benchmarks.output_contract
```

| Experiment | Input | Measurements | Recorded output |
| --- | --- | --- | --- |
| Lexical retrieval | [Synthetic records and gold labels](../datasets/retrieval.json) | Precision@3, recall@3, MRR@3, nDCG@3 | [retrieval.json](results/retrieval.json) |
| Agent runtime | Five scripted decisions | Expected vs. actual terminal status | [agent.json](results/agent.json) |
| Output contract | Five hand-written strings | Expected vs. actual schema acceptance | [contract.json](results/contract.json) |

These fixtures exercise the mechanics under fixed parameters. BM25 uses k1=1.2, b=0.75. Ties use document IDs. Ranking metrics are macro averages over queries; precision uses the requested k as denominator even when fewer results are returned. MRR is truncated at k, and nDCG uses binary labels.

Results are deterministic for the same data and implementation. No provider model participated in these three runs. The retrieval fixture deliberately includes vocabulary mismatches to expose the limits of lexical search. It is small, synthetic and not representative of production accuracy. Agent and JSON checks are software contract tests, not LLM performance measurements. No pricing or latency claims are made.
