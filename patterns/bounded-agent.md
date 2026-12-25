# Bounded agent

Permit controlled action selection within an explicit runtime.

```text
policy -> validate -> tool -> observation -> stop or repeat
```

## Minimal implementation

```python
from aae.agent import Tool, run_agent
result = run_agent(lambda h: {'final':'done'}, [], 2)
```

**Use:** Use when task paths cannot be known entirely in advance.

**Trade-off:** A fixed workflow is easier to audit. Never give an unrestricted agent destructive tools.

**Verify:** Test denied tools, malformed actions and budget exhaustion.

See the implementation in [aae](../aae/) and the suite in [tests](../tests/).
