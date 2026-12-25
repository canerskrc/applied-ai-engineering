# Document comparison

Compare like-for-like provisions. Replace the variables with task-specific input before use.

**Inputs:** left, right, fields.

## Prompt

```text
Compare {{left}} and {{right}} on {{fields}}. Produce one row per field with both values, original units, source sections, and difference. Mark absent or incomparable fields explicitly.
```

## Small example

Input: A: deductible EUR 500; B: deductible USD 500.

Expected behavior: Incomparable until currency conversion basis is supplied.

## Check before shipping

Test mismatched units, conflicting revisions and missing pages.
