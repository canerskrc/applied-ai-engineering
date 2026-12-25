# Fallback

Return an explicitly reduced result when a dependency is unavailable.

```text
primary -> known transient error -> fallback -> DEGRADED
```

## Minimal implementation

```python
from aae.production import with_fallback
result = with_fallback(lambda: 'live', lambda: 'cached')
```

**Use:** Use when cached or partial information remains meaningful.

**Trade-off:** Do not mask permission errors or return stale data as fresh.

**Verify:** Inject timeout and verify DEGRADED, then inspect cache age.

See the implementation in [aae](../aae/) and the suite in [tests](../tests/).
