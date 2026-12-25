# Agent engineering

An agent selects actions; its runtime owns permissions and budgets. A model producing a tool name is not authorization to execute it.

- [Tool contracts](tool-contracts.md) — Publish narrow tool names, required parameters and typed results.
- [State and memory](state-and-memory.md) — Use a state structure for task progress and an append-only history of observations.
- [Termination and budgets](termination.md) — A step limit bounds calls through a single loop; independent deadlines, rate limits and output caps cover blocking calls.
- [Planner-worker orchestration](multi-agent.md) — Separate planning from execution only if the decomposition adds value.
- [External tool boundaries](mcp-boundaries.md) — MCP and other adapters make tools discoverable; discovery does not authorize usage.
