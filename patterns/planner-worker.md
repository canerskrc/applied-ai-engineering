# Planner worker

Split a task into independently executable work units.

```text
plan -> validate tasks -> worker pool -> ordered results
```

## Minimal implementation

```python
from aae.patterns import fan_out
results = fan_out([2, 3], lambda n: n * n)
```

**Use:** Use for independent subtasks with a defined output contract.

**Trade-off:** Dependent tasks need a DAG or sequential execution; parallelism can overload providers.

**Verify:** Verify ordered aggregation, exceptions and worker limits.

See the implementation in [aae](../aae/) and the suite in [tests](../tests/).
