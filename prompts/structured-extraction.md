# Structured extraction

Extract fields without inventing values. Replace the variables with task-specific input before use.

**Inputs:** document, schema.

## Prompt

```text
Extract {{schema}} from {{document}}. Return exactly one JSON object with the requested keys. Use null for missing values; retain original units and currency. Do not infer values that are not explicitly stated.
```

## Small example

Input: Invoice: total 42 EUR, invoice date missing; schema: total, currency, date.

Expected behavior: {"total":42,"currency":"EUR","date":null}

## Check before shipping

Check exact keys, types and field-level provenance. A syntactically valid JSON object may still contain incorrect data.
