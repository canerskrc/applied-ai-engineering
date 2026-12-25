# Uncertainty and abstention

Avoid unsupported confidence scores. Replace the variables with task-specific input before use.

**Inputs:** question, records.

## Prompt

```text
Answer {{question}} from {{records}}. Return ANSWERED, PARTIAL or ABSTAIN with the specific evidence gap. Do not assign a probability unless calibrated measurements are supplied.
```

## Small example

Input: Question asks 2027 earnings; records cover 2025 only.

Expected behavior: ABSTAIN; 2027 result absent.

## Check before shipping

Test unanswerable queries as well as supported ones; measure false answers.
