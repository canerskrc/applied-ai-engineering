# Zero shot routing

Route an incoming task to a known destination. Replace the variables with task-specific input before use.

**Inputs:** request, routes.

## Prompt

```text
Choose one route from {{routes}} for {{request}}. Return route and a brief justification. If multiple routes are plausible without more information, return CLARIFY and one question.
```

## Small example

Input: Routes: SEARCH, CALCULATE, CLARIFY. Request: 'What is 15% of 400?'

Expected behavior: CALCULATE; requires arithmetic.

## Check before shipping

Use an unknown-intent fixture. Do not execute a tool based only on a routing label without permission checks.
