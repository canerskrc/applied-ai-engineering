# Sql drafting

Draft a read-only data query. Replace the variables with task-specific input before use.

**Inputs:** schema, question.

## Prompt

```text
Write a single read-only SELECT query for {{question}} using only {{schema}}. Use named parameters for values. Explain joins and aggregation grain briefly. If a required column is absent, stop and ask. Do not execute the query.
```

## Small example

Input: Schema orders(id, amount, created_at); question total order amount by day.

Expected behavior: One SELECT grouped by the date expression; dialect must be confirmed if unspecified.

## Check before shipping

Use a real read-only DB role, SQL parser and query budget; a SELECT prefix check is not sufficient.
