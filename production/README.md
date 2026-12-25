# Production engineering

These examples demonstrate local mechanisms only. They are not drop-in infrastructure for distributed systems.

- [Circuit breakers and rate limiting](reliability.md) — Bound failure cascades with a breaker; enforce request admission through a window or token bucket.
- [Graceful degradation](graceful-degradation.md) — Fallback must expose stale or reduced functionality.
- [Observability](observability.md) — Trace request ID, component, duration, model version and decision status, not raw PII.
- [Security and governance](security-and-governance.md) — Separate identity, data access, tool permissions and model instructions.
- [Release checklist](release-checklist.md) — Before release, pin provider/model versions and data snapshots, define SLOs, test fallback, validate authorization boundaries, review log retention, prepare rollback and designate an incident owner..
