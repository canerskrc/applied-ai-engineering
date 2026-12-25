---
name: code-review
description: Review a patch for correctness, safety and regression risk.
---

# Code review

## Procedure

1. Read the contract and changed code.
2. Trace inputs through changed branches.
3. Look for invalid state, error paths and side effects.
4. Suggest one regression test per material issue.

## Deliverable

File/line, trigger, impact, test.

## Boundary

No invented line numbers; distinguish possible defects from verified ones.

## Example

A new dictionary lookup lacks a missing-key check; test a missing key.
