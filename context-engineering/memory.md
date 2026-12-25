# Scoped memory

Separate per-task working state from durable user preferences. Store provenance, tenant, timestamp and expiry. Retrieve narrowly; support deletion. Avoid storing raw secrets or model-generated assumptions as facts.

## Verify

Create two session IDs; assert memory writes from one never appear in the other's context. Measure stale-record retrieval.

[Related implementation or experiment](../agent-engineering/state-and-memory.md)
