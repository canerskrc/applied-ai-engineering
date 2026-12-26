# Zero-shot prompting

Specify an outcome without demonstrations.

**Türkçe:** Örnek vermeden istenen sonucu net olarak belirt.

**Family:** Foundation · **Level:** Core

## Method

Run the simplest direct task first and save its outputs as the baseline.

## Use when

The label set is clear and common.

## Avoid when

Domain-specific boundaries are ambiguous or examples are needed.

## Evaluate

Measure per-label recall and UNKNOWN behavior; compare with few-shot.

## Prompt

```text
Classify {{input}} into exactly one of {{labels}}. Use UNKNOWN when the evidence is insufficient. Return the label and one supporting excerpt.
```

## Prompt (TR)

```text
{{input}} girdisini {{labels}} içinden tam olarak bir sınıfa ata. Kanıt yetersizse UNKNOWN kullan. Etiketi ve destekleyen bir alıntıyı döndür.
```

## Synthetic example input

```json
{
  "input": "The reset link expired",
  "labels": "ACCOUNT_ACCESS, BILLING, OTHER, UNKNOWN"
}
```

The example is a fixture, not an observed model result.
