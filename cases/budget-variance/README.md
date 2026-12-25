# Budget variance review

Explain category-level overspend using verified figures.

## Approach

Parse amounts as decimals; calculate absolute and relative variance; mark zero denominator; provide explanatory prompt.

## Run

From the repository root:

```bash
python -m examples.run_cases
```

Inspect the `finance` object. Input data: [cases.json](../../datasets/cases.json). Implementation: [cases.py](../../aae/cases.py).

Expected: Hosting +225.00 and +22.50%; training +50, relative percentage undefined.

## Model handoff

Use the deterministic output as the evidence for a model response:

```text
Summarize the supplied budget variance review result. Preserve values, record IDs,
units and missing fields. Do not make a decision or infer a cause.
Result: {{result}}
```

**Evaluate:** Exact decimal outputs, correct zero-denominator behavior, no fabricated reason codes.

**Scope:** Synthetic single-currency budget; no accounting advice.
