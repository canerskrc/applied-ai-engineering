---
name: data-quality-audit
description: Audit a tabular dataset before using it in modeling or reporting.
---

# Data quality audit

## Procedure

1. Read schema and identify primary key.
2. Count missing values, invalid ranges and duplicate IDs.
3. Inspect consistency of units and category labels.
4. Report sample rows and propose remediation without silently changing data.

## Deliverable

Check, affected count, example IDs, action.

## Boundary

Report denominators; protect personal identifiers.

## Example

Two rows share C1: duplicate count is one extra occurrence.
