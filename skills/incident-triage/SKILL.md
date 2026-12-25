---
name: incident-triage
description: Review logs and route an incident for human investigation.
---

# Incident triage

## Procedure

1. Group events by service and time window.
2. Identify actual errors and affected requests.
3. Record severity using supplied rules.
4. Escalate when evidence or rules are missing.

## Deliverable

Observed event, rule, priority, next check.

## Boundary

Do not execute remediation or infer causality from ordering.

## Example

Timeout and deployment overlap: check dependency metrics before attributing cause.
