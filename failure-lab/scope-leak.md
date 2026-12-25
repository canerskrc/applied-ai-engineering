# Scope leak

**Failure:** An unrestricted corpus contains private records.

**Unsafe baseline:** Selecting a result before access filtering can reveal a restricted record.

## Reproduce and verify

```bash
python -m examples.failure_lab
```

Inspect `scope_leak`: the fixture demonstrates the unsafe assumption and checks the guard.

**Repair:** Rank only records in the authorized scope.

**Pass condition:** the `guard` field is true.

**Remaining risk:** Real scope must come from authenticated identity, not a user-supplied parameter.

This is a controlled offline experiment, not a measured model attack rate.
