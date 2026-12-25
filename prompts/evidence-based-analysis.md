# Evidence based analysis

Ground an answer in supplied records. Replace the variables with task-specific input before use.

**Inputs:** evidence, question.

## Prompt

```text
Answer the question using only the supplied records.

Evidence:
{{evidence}}

Question:
{{question}}

Label every material claim with its record ID. Separate facts, inferences and absent evidence. If the answer is not supported, return ABSTAIN with the missing evidence.
```

## Small example

Input: D1: refunds require receipt; question: Can I obtain a refund without receipt?

Expected behavior: D1 establishes a receipt requirement. An exception is not evidenced; ABSTAIN on exceptions.

## Check before shipping

A citation can exist but fail to entail the claim. Score claim-level support and abstention on unanswerable items.
