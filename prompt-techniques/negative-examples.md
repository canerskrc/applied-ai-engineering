# Contrastive and negative examples

Show correct and incorrect responses to clarify a boundary.

**Türkçe:** Sınırı netleştirmek için iyi ve hatalı örnek göster.

**Family:** Foundation · **Level:** Core

## Method

A positive/negative pair narrows the expected behavior. Explain why the negative violates the contract.

## Use when

Specific recurring failure modes can be demonstrated safely.

## Avoid when

Examples would confuse the task or introduce sensitive data.

## Evaluate

Count fabricated values and null handling errors on missing-field fixtures.

## Prompt

```text
For {{task}}, correct behavior: {{positive}}. Incorrect behavior: {{negative}}. Process {{input}}. Return the corrected output and identify the applicable rule. Never repeat the incorrect behavior as a recommendation.
```

## Prompt (TR)

```text
{{task}} için doğru davranış: {{positive}}. Hatalı davranış: {{negative}}. {{input}} girdisini işle. Düzeltilmiş çıktıyı ve geçerli kuralı döndür. Hatalı davranışı öneri olarak tekrarlama.
```

## Synthetic example input

```json
{
  "task": "Extract missing invoice fields",
  "positive": "Missing VAT -> null",
  "negative": "Missing VAT -> guessed 20%",
  "input": "Invoice A1; total 80 EUR; VAT omitted"
}
```

The example is a fixture, not an observed model result.
