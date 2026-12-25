# Hallucinated citation

**Failure:** A model cites a nonexistent source ID.

**Unsafe baseline:** A prose answer is accepted without checking its references.

## Reproduce and verify

```bash
python -m examples.failure_lab
```

Inspect `citation`: the fixture demonstrates the unsafe assumption and checks the guard.

**Repair:** Reject IDs absent from the retrieval set.

**Pass condition:** the `guard` field is true.

**Remaining risk:** Still verify that each existing citation supports its claim; ID checks cannot do so.

This is a controlled offline experiment, not a measured model attack rate.
