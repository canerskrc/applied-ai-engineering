# Router

Choose a known path before running the expensive step.

```text
request -> label -> allowlisted handler
```

## Minimal implementation

```python
from aae.patterns import route
result = route('search', {'search': str}, 42)
```

**Use:** Use when a few handlers cover distinguishable intents.

**Trade-off:** Ambiguous requests need a clarification path. A wrong route is still a wrong answer.

**Verify:** Test unknown labels and routing precision on examples.

See the implementation in [aae](../aae/) and the suite in [tests](../tests/).
