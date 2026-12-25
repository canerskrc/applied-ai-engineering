# Root cause analysis

Separate hypotheses from evidence. Replace the variables with task-specific input before use.

**Inputs:** observations.

## Prompt

```text
List at most three hypotheses that could explain {{observations}}. For each, list supporting evidence, missing evidence and a falsifiable test. Rank by current evidence, not rhetorical confidence.
```

## Small example

Input: Latency rises while worker queue grows; CPU data absent.

Expected behavior: Queue saturation is a hypothesis; inspect arrival and service rates.

## Check before shipping

A plausible hypothesis is not root cause; require tests that could disprove it.
