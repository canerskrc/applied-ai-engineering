# Production bottleneck

Estimate output across three stages that share the same mass-flow basis.

## Approach

Validate stage units; select the lowest hourly rate; multiply by available hours; summarize verified result.

## Run

From the repository root:

```bash
python -m examples.run_cases
```

Inspect the `production` object. Input data: [cases.json](../../datasets/cases.json). Implementation: [cases.py](../../aae/cases.py).

Expected: Packer: 1,500 kg/h; 8 hours -> 12,000 kg.

## Model handoff

Use the deterministic output as the evidence for a model response:

```text
Summarize the supplied production bottleneck result. Preserve values, record IDs,
units and missing fields. Do not make a decision or infer a cause.
Result: {{result}}
```

**Evaluate:** Exact capacity and bottleneck identity; sensitivity to downtime and conversion yield.

**Scope:** This is steady-state capacity, not simulation of batch tanks, buffers, sanitation or yields.
