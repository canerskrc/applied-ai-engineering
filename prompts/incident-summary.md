# Incident summary

Summarize a synthetic incident timeline. Replace the variables with task-specific input before use.

**Inputs:** events.

## Prompt

```text
From {{events}}, write a timeline containing observed events, affected components, gaps and next verification steps. Do not infer root cause from correlation. Keep timestamps in their original timezone.
```

## Small example

Input: 10:00 timeout; 10:05 deploy notification.

Expected behavior: Observed timeout precedes notification. Causality is unestablished.

## Check before shipping

Check ordering, timestamp fidelity and unsupported causal claims.
