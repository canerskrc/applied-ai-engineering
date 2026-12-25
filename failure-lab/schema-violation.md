# Schema violation

**Failure:** A model returns boolean where an integer is required.

**Unsafe baseline:** In Python, isinstance(True, int) is true.

## Reproduce and verify

```bash
python -m examples.failure_lab
```

Inspect `schema`: the fixture demonstrates the unsafe assumption and checks the guard.

**Repair:** Compare exact field types and reject unexpected keys.

**Pass condition:** the `guard` field is true.

**Remaining risk:** Also validate ranges, relationships and payload size in real applications.

This is a controlled offline experiment, not a measured model attack rate.
