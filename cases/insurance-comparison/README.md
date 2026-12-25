# Insurance comparison

Compare two synthetic coverage records without guessing missing values.

## Approach

Extract terms; align fields and units; compare; route incompatible or missing currency to review.

## Run

From the repository root:

```bash
python -m examples.run_cases
```

Inspect the `insurance` object. Input data: [cases.json](../../datasets/cases.json). Implementation: [cases.py](../../aae/cases.py).

Expected: Deductible numeric values differ; limit numeric values match. Both monetary fields are INCOMPARABLE because currency is missing on the right.

## Model handoff

Use the deterministic output as the evidence for a model response:

```text
Summarize the supplied insurance comparison result. Preserve values, record IDs,
units and missing fields. Do not make a decision or infer a cause.
Result: {{result}}
```

**Evaluate:** Field accuracy, missing-value recall, unsupported comparison count.

**Scope:** Never decide coverage eligibility or recommend a real policy from this exercise.
