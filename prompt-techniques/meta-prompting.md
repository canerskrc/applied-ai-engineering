# Meta-prompting

Draft a candidate prompt from requirements and test conditions.

**Türkçe:** Gereksinim ve test koşullarından aday prompt üret.

**Family:** Optimization · **Level:** Intermediate

## Method

Use generated prompts as candidates only. Version them, review for unsafe instructions and test against a held-out dataset.

## Use when

The task contract is explicit but prompt variants need exploration.

## Avoid when

The model optimizes on the same examples used for final evaluation.

## Evaluate

Measure candidate performance, robustness and cost versus original.

## Prompt

```text
Design a minimal candidate prompt for {{task}} with {{constraints}}. Include named variables, input/output contract, missing-data behavior and one negative case. Explain the expected improvement briefly. Do not claim it was tested.
```

## Prompt (TR)

```text
{{task}} için {{constraints}} altında minimal aday prompt tasarla. İsimli değişkenler, girdi/çıktı sözleşmesi, eksik veri davranışı ve bir olumsuz vaka ekle. Beklenen iyileşmeyi kısaca açıkla. Test edildiğini iddia etme.
```

## Synthetic example input

```json
{
  "task": "Classify support requests",
  "constraints": "Fixed label set; abstain when unclear"
}
```

The example is a fixture, not an observed model result.
