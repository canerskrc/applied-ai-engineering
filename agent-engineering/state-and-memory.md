# State and memory

Use a state structure for task progress and an append-only history of observations. Avoid passing secrets to the policy. For durable state, set session identity, retention and concurrency rules.

## Verify

Replay a trace with an identical scripted policy. The state transition sequence should match.

[Related implementation or experiment](../examples/agent_demo.py)
