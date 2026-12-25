# Banking policy lookup

A staff member asks about password reset rules.

## Approach

Filter scope before ranking; retrieve relevant excerpts; present evidence to a reviewer.

## Run

From the repository root:

```bash
python -m examples.run_cases
```

Inspect the `policy` object. Input data: [cases.json](../../datasets/cases.json). Implementation: [cases.py](../../aae/cases.py).

Expected: Only P01 is relevant to the public staff query; P03 is restricted.

## Model handoff

Use the deterministic output as the evidence for a model response:

```text
Summarize the supplied banking policy lookup result. Preserve values, record IDs,
units and missing fields. Do not make a decision or infer a cause.
Result: {{result}}
```

**Evaluate:** Recall of labeled evidence, scope leakage, false answer rate.

**Scope:** A matched excerpt is not an authoritative answer. Never use real credentials or private bank records.
