# Agent loop

**Failure:** A policy repeatedly calls the same tool.

**Unsafe baseline:** No termination condition causes unbounded work.

## Reproduce and verify

```bash
python -m examples.failure_lab
```

Inspect `loop`: the fixture demonstrates the unsafe assumption and checks the guard.

**Repair:** Enforce a hard step limit and return STEP_LIMIT.

**Pass condition:** the `guard` field is true.

**Remaining risk:** Wall time, token spend and external retries need independent budgets.

This is a controlled offline experiment, not a measured model attack rate.
