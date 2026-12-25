# Service incident triage

Identify log rows needing investigation based on predefined rules.

## Approach

Apply error or latency >= 1,000 ms rule; return IDs; send to human triage.

## Run

From the repository root:

```bash
python -m examples.run_cases
```

Inspect the `incident` object. Input data: [cases.json](../../datasets/cases.json). Implementation: [cases.py](../../aae/cases.py).

Expected: L2 and L3 need review; L1 does not match the rule.

## Model handoff

Use the deterministic output as the evidence for a model response:

```text
Summarize the supplied service incident triage result. Preserve values, record IDs,
units and missing fields. Do not make a decision or infer a cause.
Result: {{result}}
```

**Evaluate:** Rule match accuracy, missed severe events, review volume.

**Scope:** This flags events, not root cause or actual incident severity.
