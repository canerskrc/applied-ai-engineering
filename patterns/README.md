# Design patterns

Small control-flow examples, not complete distributed systems. Start with a fixed path; add complexity only when the task requires it.

- [Router](router.md) — Choose a known path before running the expensive step.
- [Planner worker](planner-worker.md) — Split a task into independently executable work units.
- [Evaluator optimizer](evaluator-optimizer.md) — Refine an imperfect output within a fixed budget.
- [Fallback](fallback.md) — Return an explicitly reduced result when a dependency is unavailable.
- [Human approval](human-approval.md) — Separate proposing an action from executing it.
- [Structured output](structured-output.md) — Validate an explicit output contract before downstream consumption.
- [Retrieval fusion](retrieval-fusion.md) — Merge ranked lists when evidence comes from distinct rankers.
- [Bounded agent](bounded-agent.md) — Permit controlled action selection within an explicit runtime.
