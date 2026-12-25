---
name: document-extraction
description: Extract specified fields from a document into a strict schema.
---

# Document extraction

## Procedure

1. Read schema and available pages.
2. Extract literal values with source locations.
3. Normalize only when a documented conversion exists.
4. Validate required keys, types and missing entries.

## Deliverable

JSON record plus field-to-source mapping.

## Boundary

Missing is null, never a plausible value.

## Example

Invoice omits date: null rather than today's date.
