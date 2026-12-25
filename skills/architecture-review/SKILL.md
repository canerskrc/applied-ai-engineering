---
name: architecture-review
description: Review a system diagram or component inventory for reliability and coupling.
---

# Architecture review

## Procedure

1. Identify service boundaries and state owners.
2. Map synchronous dependencies and single points of failure.
3. Trace timeout and recovery for one critical path.
4. Rank concrete risks by severity and propose a verification test.

## Deliverable

Finding, evidence, impact, recommendation, test.

## Boundary

Do not assume infrastructure or load that was not described.

## Example

A service calls one cache with no fallback: report the dependency and test cache loss.
