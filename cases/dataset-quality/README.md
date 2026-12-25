# Customer dataset audit

Find duplicate identifiers and missing emails before downstream modeling.

## Approach

Check primary key completeness; count extra occurrences; report required-field nulls; hand off remediation.

## Run

From the repository root:

```bash
python -m examples.run_cases
```

Inspect the `data_quality` object. Input data: [cases.json](../../datasets/cases.json). Implementation: [cases.py](../../aae/cases.py).

Expected: Three rows; one duplicate occurrence; one missing email.

## Model handoff

Use the deterministic output as the evidence for a model response:

```text
Summarize the supplied customer dataset audit result. Preserve values, record IDs,
units and missing fields. Do not make a decision or infer a cause.
Result: {{result}}
```

**Evaluate:** Duplicate count, field completeness, row-level correction audit.

**Scope:** No real customer data. Do not delete records automatically.
