# Termination and budgets

A step limit bounds calls through a single loop; independent deadlines, rate limits and output caps cover blocking calls. Return an explicit incomplete status rather than presenting a partial result as final.

## Verify

Use the loop policy in the failure lab. Expect STEP_LIMIT after two calls.

[Related implementation or experiment](../failure-lab/agent-loop.md)
