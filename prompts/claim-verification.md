# Claim verification

Check each claim against evidence. Replace the variables with task-specific input before use.

**Inputs:** claims, sources.

## Prompt

```text
For each claim in {{claims}}, find supporting or contradicting excerpts in {{sources}}. Return claim, source ID, excerpt and verdict: SUPPORTED, CONTRADICTED or INSUFFICIENT. Distinguish partial support from full support.
```

## Small example

Input: Claim: retention is 90 days; source A: backups retained 30 days.

Expected behavior: CONTRADICTED if the same backup policy is referenced; otherwise INSUFFICIENT.

## Check before shipping

Check entity and time qualifiers. Verify each excerpt exists in the source.
