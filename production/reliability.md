# Circuit breakers and rate limiting

Bound failure cascades with a breaker; enforce request admission through a window or token bucket. The local breaker tests recovery after cooldown; it is not thread-safe or distributed.

## Verify

Inject TimeoutError, verify the open circuit avoids calls, then advance a fake clock and confirm recovery.

[Related implementation or experiment](../aae/production.py)
