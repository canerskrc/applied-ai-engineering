# Tool permissions

**Failure:** A policy requests a tool outside its registry.

**Unsafe baseline:** Dispatching arbitrary names can trigger unapproved actions.

## Reproduce and verify

```bash
python -m examples.failure_lab
```

Inspect `tool_permissions`: the fixture demonstrates the unsafe assumption and checks the guard.

**Repair:** Use an allowlist and validate arguments before execution.

**Pass condition:** the `guard` field is true.

**Remaining risk:** An allowlist alone does not authorize a tool's data access or side effects.

This is a controlled offline experiment, not a measured model attack rate.
