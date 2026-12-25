# Evaluator optimizer

Refine an imperfect output within a fixed budget.

```text
draft -> evaluate -> revise (bounded) -> review or accept
```

## Minimal implementation

```python
from aae.patterns import revise
result = revise(0, lambda n: n >= 2, lambda n: n + 1)
```

**Use:** Use when the quality criterion is observable and revisions are inexpensive.

**Trade-off:** A judge sharing the generator's blind spots may reward wrong outputs. Avoid unbounded reflection.

**Verify:** Verify failure after max_revisions and a positive acceptance fixture.

See the implementation in [aae](../aae/) and the suite in [tests](../tests/).
