# Abstention and uncertainty

Return explicit evidence gaps, not fabricated confidence.

**Türkçe:** Uydurulmuş güven yerine somut kanıt boşlukları döndür.

**Family:** Grounding · **Level:** Core

## Method

Include answerable and unanswerable gold items. If confidence estimates are required, calibrate against labeled outcomes rather than treating model self-report as probability.

## Use when

Errors from confident invention are costly.

## Avoid when

Abstention is used to hide poor retrieval or weak instructions.

## Evaluate

Measure answer coverage, false-answer rate and abstention accuracy.

## Prompt

```text
Answer {{question}} with {{evidence}}. Choose ANSWERED, PARTIAL or ABSTAIN. Provide supported claims and missing evidence. Do not assign a numeric confidence score without calibration data.
```

## Prompt (TR)

```text
{{question}} sorusunu {{evidence}} ile yanıtla. ANSWERED, PARTIAL veya ABSTAIN seç. Desteklenen iddialar ve eksik kanıtı ver. Kalibrasyon verisi olmadan sayısal güven skoru atama.
```

## Synthetic example input

```json
{
  "question": "What was the 2027 revenue?",
  "evidence": "2025 audited revenue only."
}
```

The example is a fixture, not an observed model result.
