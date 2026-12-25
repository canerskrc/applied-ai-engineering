# Tool contracts

Publish narrow tool names, required parameters and typed results. Validate arguments before execution, reject unknown actions, and return structured failure states.

## Verify

Send bool to an int argument and try an unregistered tool: both must fail without execution.

[Related implementation or experiment](../aae/agent.py)
