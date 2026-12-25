# Requirements discovery

Turn an ambiguous request into testable requirements. Replace the variables with task-specific input before use.

**Inputs:** request, constraints.

## Prompt

```text
Given {{request}} and {{constraints}}, identify observed needs, assumptions and open questions. Draft acceptance criteria in Given/When/Then form. Do not turn assumptions into committed requirements.
```

## Small example

Input: Request: 'Automatically remind customers before renewals.'

Expected behavior: Ask lead time, opt-out and channel; draft criteria conditional on those choices.

## Check before shipping

Review contradictions and unmeasurable criteria with stakeholders.
