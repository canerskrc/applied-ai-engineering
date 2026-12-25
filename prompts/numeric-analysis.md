# Numeric analysis

Keep computation outside language generation. Replace the variables with task-specific input before use.

**Inputs:** computed_results, units.

## Prompt

```text
Explain {{computed_results}} using {{units}}. Preserve numeric values, identify the largest relevant differences and state assumptions. Do not recalculate, round or invent missing metrics. Flag inconsistent units for review.
```

## Small example

Input: Hosting variance: +225 EUR; planned=1000 EUR; variance_pct=22.50.

Expected behavior: Hosting spent EUR 225 above plan (22.50%); cause is not supplied.

## Check before shipping

Compare all numeric tokens to the verified source table.
