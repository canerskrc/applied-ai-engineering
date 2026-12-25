# Applied AI Engineering

[Türkçe](README.tr.md) · [Start here](START_HERE.md) · [Contribute](CONTRIBUTING.md)

**A working reference for building AI applications that can be tested, debugged and maintained.**

A useful answer is not enough. An AI system must also deal with missing evidence, invalid tool calls, stale data and unavailable dependencies. This repository collects small examples of those problems and the engineering choices that address them.

Start with a prompt, an architecture decision or a failing test. The Python examples use the standard library; a few optional experiments connect to a locally installed model.

## Start in under a minute

Python 3.10 or later. From the repository root:

```bash
python -m unittest discover -s tests -v
python -m examples.run_cases
python -m examples.failure_lab
python -m benchmarks.run
```

No account, API key, downloaded model or vector database is required for these commands.

## What are you trying to do?

| Goal | Start here |
| --- | --- |
| Get consistent, evidence-based model output | [Prompt library](prompts/README.md) · [Evaluation](evaluation/README.md) |
| Give an agent a reusable procedure | [Agent skills](skills/README.md) |
| Select the right architecture | [Decision atlas](decision-atlas/README.md) · [Design patterns](patterns/README.md) |
| Build retrieval and manage evidence | [RAG engineering](rag-engineering/README.md) · [Context engineering](context-engineering/README.md) |
| Design and constrain tool-using agents | [Agent engineering](agent-engineering/README.md) |
| Solve a business problem | [Applied cases](cases/README.md) |
| Investigate a failure | [Failure lab](failure-lab/README.md) · [Anti-patterns](anti-patterns/README.md) |
| Improve a system before release | [Production engineering](production/README.md) · [Evaluation](evaluation/README.md) |
| Understand an original research idea | [Research to code](research-to-code/README.md) |
| Read or run a small implementation | [Python cookbook](cookbook/README.md) · [Core](aae/) |
| Compare methods on the same inputs | [Benchmarks](benchmarks/README.md) · [Data](datasets/README.md) |

## A few examples

### Do not use an agent for arithmetic

The manufacturing case calculates output with ordinary code, then hands verified figures to a model for explanation.

```python
from aae.cases import bottleneck

stages = [
    {"stage": "pasteurizer", "kg_per_hour": 2000},
    {"stage": "packer", "kg_per_hour": 1500},
]
print(bottleneck(stages, hours=8))
# {'stage': 'packer', 'capacity_kg': 12000}
```

See [production capacity](cases/production-capacity/README.md) for the assumptions that make this calculation valid.

### A tool request is not permission

The runtime validates tool names and arguments outside the model, and stops after a bounded number of steps.

```python
from aae.agent import Tool, run_agent

tools = [Tool("double", lambda x: x * 2, {"x": int})]
result = run_agent(lambda history: {"tool": "delete", "args": {}}, tools)
assert result["status"] == "DENIED"
```

See [the runtime](aae/agent.py) and [failure lab](failure-lab/README.md).

### Measure the retrieval before adding a generator

The first offline fixture compares two lexical rankers on 13 synthetic records and 12 labeled queries. Some queries deliberately use different vocabulary from the expected documents.

| Method | Precision@3 | Recall@3 | MRR@3 | nDCG@3 |
| --- | ---: | ---: | ---: | ---: |
| Term overlap | 0.3611 | 0.8333 | 0.8333 | 0.8333 |
| BM25 | 0.3611 | 0.8333 | 0.8333 | 0.8333 |

Both methods miss the synonym-heavy queries. Neither wins on this fixture. See the [recorded per-query results](benchmarks/results/retrieval.json), rather than treating aggregate numbers as model accuracy.

## Optional: use a local language model

Install and start Ollama separately and select a model already installed on your machine.

```bash
python -m examples.local_rag --model YOUR_INSTALLED_MODEL --question "What requires a receipt?"
python -m examples.local_agent --model YOUR_INSTALLED_MODEL
```

The local adapter uses the [Ollama generate endpoint](https://docs.ollama.com/api/generate). Replace the model placeholder before running. The model examples use a real local endpoint when available, but are not part of the offline test suite. The scripted agent is not a model evaluation; a lexical retriever is not a semantic retriever. Read the limitation notes before extending the examples.

## Scope

The repository includes original synthetic datasets, small Python mechanisms, reusable procedures and practical notes. It does not contain client data, production credentials, an enterprise-ready agent platform or a model leaderboard.

- [How to contribute](CONTRIBUTING.md)
- [Templates](templates/README.md)
- [Release notes](CHANGELOG.md)
- [Maintainer guide](docs/maintainer-guide.md)
- [Release verification](docs/validation.md)
- [Roadmap](ROADMAP.md)
- [Security](SECURITY.md)

Maintained by Caner Sekerci and contributors. [MIT license](LICENSE).
