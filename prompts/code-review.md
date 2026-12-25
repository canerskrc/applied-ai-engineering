# Code review

Find concrete engineering defects. Replace the variables with task-specific input before use.

**Inputs:** diff, contract.

## Prompt

```text
Review {{diff}} against {{contract}}. Prioritize incorrect behavior, data loss and security defects. For each finding give file/line, trigger, impact and a focused regression test. Do not report speculative issues as facts.
```

## Small example

Input: A function now divides by count without handling count=0.

Expected behavior: Report zero-division regression with an empty-input test.

## Check before shipping

Grade actionable findings against seeded bugs; avoid rewarding sheer finding count.
