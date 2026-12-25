# Human approval

Separate proposing an action from executing it.

```text
proposal -> trusted approval gate -> execute
```

## Minimal implementation

```python
from aae.patterns import approval_gate
result = approval_gate('send', print, False)
```

**Use:** Use for money movement, external messages and irreversible changes.

**Trade-off:** A Boolean is only a teaching example. Real approval must bind identity, exact action, expiry and idempotency.

**Verify:** Assert execute is never called for pending approval.

See the implementation in [aae](../aae/) and the suite in [tests](../tests/).
