# Context compression

Select evidence while preserving provenance and exceptions.

**Türkçe:** Kanıt seçerken kaynak ve istisnaları koru.

**Family:** Grounding · **Level:** Intermediate

## Method

Compare full evidence with the compressed set. The application uses actual token counts for a hard limit.

## Use when

Context length is a measured cost or latency problem.

## Avoid when

Compression removes exceptions or original evidence.

## Evaluate

Test answerability, excerpt fidelity and token use.

## Prompt

```text
For {{question}}, select relevant excerpts from {{records}} within {{budget}}. Preserve IDs, dates, negation, exceptions and figures. Return selected excerpts and omitted topics. No new facts; flag if required evidence cannot fit.
```

## Prompt (TR)

```text
{{question}} için {{records}} kayıtlarından {{budget}} sınırında ilgili alıntıları seç. Kimlikleri, tarihleri, olumsuzlukları, istisnaları ve sayıları koru. Seçilen alıntıları ve çıkarılan konuları döndür. Yeni gerçek üretme; gerekli kanıt sığmazsa bildir.
```

## Synthetic example input

```json
{
  "question": "Can a contractor access the portal?",
  "records": "D1 all employees eligible. D2 contractor requires sponsor approval.",
  "budget": "100 words"
}
```

The example is a fixture, not an observed model result.
