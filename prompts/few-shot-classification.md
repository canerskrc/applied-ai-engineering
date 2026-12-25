# Few shot classification

Set explicit class boundaries with examples. Replace the variables with task-specific input before use.

**Inputs:** examples, message.

## Prompt

```text
Classify {{message}} using these labeled examples: {{examples}}. Return one label from the demonstrated set, or UNKNOWN when none applies. Include a one-sentence justification based on the input.
```

## Small example

Input: Examples: 'cannot sign in' -> ACCESS; 'wrong total' -> BILLING. Message: 'I forgot my password.'

Expected behavior: ACCESS; password recovery concerns account access.

## Check before shipping

Class imbalance and ambiguous tickets can hide weak classes. Report per-class precision and recall on held-out tickets.
