# Prompt ab

Compare prompt variants without cherry-picking. Replace the variables with task-specific input before use.

**Inputs:** task, variants, dataset.

## Prompt

```text
Use {{task}}, {{variants}} and {{dataset}} to propose a blind A/B evaluation. Define primary metric, failure taxonomy, held-out cases and tie-breaking rule before examining outcomes. Do not declare a winner without results.
```

## Small example

Input: A is terse; B contains examples; dataset has 30 labeled requests.

Expected behavior: Measure macro-F1 on held-out requests; report errors and cost for both.

## Check before shipping

Avoid evaluating on examples shown in the prompt; report sample size.
