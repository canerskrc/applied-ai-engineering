# Context compression

Reduce context while preserving evidence. Replace the variables with task-specific input before use.

**Inputs:** records, question.

## Prompt

```text
Select only passages from {{records}} needed for {{question}}. Preserve record IDs, dates, negations and numerical values. Return selected excerpts and an omitted-topic list. Do not synthesize new facts.
```

## Small example

Input: Policy has a general rule and an exception for contractors.

Expected behavior: Keep both rule and exception when contractor status matters.

## Check before shipping

Compare answerability and source integrity before and after compression.
