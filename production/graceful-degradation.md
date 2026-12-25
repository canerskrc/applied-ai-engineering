# Graceful degradation

Fallback must expose stale or reduced functionality. Use it for specific transient exceptions, not arbitrary authorization or validation failures.

## Verify

Check the status when primary raises ConnectionError. It must be DEGRADED, not OK.

[Related implementation or experiment](../patterns/fallback.md)
