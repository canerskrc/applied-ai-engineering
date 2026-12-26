# Rubric-based model evaluation

Evaluate a candidate against observable acceptance criteria.

**Türkçe:** Aday çıktıyı ölçülebilir kabul kriterlerine göre değerlendir.

**Family:** Reliability · **Level:** Intermediate

## Method

Calibrate the judge with human labels; blind variant labels; reverse pair ordering when comparing. Separate evidence from opinion.

## Use when

An observable rubric exists and manual review is expensive.

## Avoid when

No human calibration or judge is treated as ground truth.

## Evaluate

Measure agreement with human labels and position bias.

## Prompt

```text
Evaluate {{candidate}} against {{reference}} using {{rubric}}. Return each criterion, pass/fail/unclear, supporting excerpt and final verdict. Do not favor length or style unless specified. Mark disagreement or missing evidence.
```

## Prompt (TR)

```text
{{candidate}} çıktısını {{reference}} ve {{rubric}} kullanarak değerlendir. Her kriter, pass/fail/unclear, destekleyen alıntı ve nihai kararı döndür. Kriterde yoksa uzunluk veya üslubu ödüllendirme. Uyuşmazlığı veya eksik kanıtı işaretle.
```

## Synthetic example input

```json
{
  "candidate": "Receipt always optional.",
  "reference": "Refunds require receipt.",
  "rubric": "Factual alignment and citations; reject contradictions."
}
```

The example is a fixture, not an observed model result.
