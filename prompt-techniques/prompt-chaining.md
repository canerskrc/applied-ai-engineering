# Prompt chaining

Pass a validated intermediate artifact to the next prompt.

**Türkçe:** Doğrulanmış ara çıktıyı sonraki prompta aktar.

**Family:** Reasoning · **Level:** Intermediate

## Method

Call A extracts an artifact; validate A. Call B consumes only the approved artifact; validate B. Each call has independent input/output contracts and failure states. This template is the downstream call.

## Use when

Stages have fixed dependencies and benefit from separate tests.

## Avoid when

A single direct answer already passes evaluation.

## Evaluate

Inject invalid upstream output and assert downstream execution stops.

## Prompt

```text
Use the validated intermediate artifact {{artifact}} to perform stage {{stage}}. Return {{contract}}. If a prerequisite is missing or the artifact fails the contract, emit REVIEW_REQUIRED. Do not re-run earlier stages.
```

## Prompt (TR)

```text
Doğrulanmış {{artifact}} ara çıktısıyla {{stage}} aşamasını gerçekleştir. {{contract}} döndür. Önkoşul eksikse veya ara çıktı sözleşmeyi ihlal ediyorsa REVIEW_REQUIRED döndür. Önceki aşamaları yeniden çalıştırma.
```

## Synthetic example input

```json
{
  "artifact": "{\"currency\":\"EUR\",\"total\":80,\"invoice_date\":null}",
  "stage": "Validate extraction completeness",
  "contract": "JSON with missing_fields and status"
}
```

The example is a fixture, not an observed model result.
