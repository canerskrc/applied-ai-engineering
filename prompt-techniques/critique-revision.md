# Critique and revision

Review an output against explicit criteria before bounded revision.

**Türkçe:** Sınırlı revizyondan önce çıktıyı açık kriterlerle incele.

**Family:** Reliability · **Level:** Intermediate

## Method

Use separate evaluator and revision stages for stronger auditability. Set max iterations; accept only on observable criteria.

## Use when

An output can be checked against a rubric or reference.

## Avoid when

The evaluator shares all blind spots and lacks independent checks.

## Evaluate

Evaluate seeded defects, false corrections and preserved facts.

## Prompt

```text
Review {{draft}} against {{rubric}} and {{evidence}}. Return defects with excerpt, failed criterion and correction. Revise only supported defects. Mark unresolved issues REVIEW_REQUIRED.
```

## Prompt (TR)

```text
{{draft}} taslağını {{rubric}} ve {{evidence}} üzerinden incele. Alıntı, sağlanmayan kriter ve düzeltmeyle kusurları döndür. Yalnızca desteklenen kusurları düzelt. Çözülemeyen sorunları REVIEW_REQUIRED olarak işaretle.
```

## Synthetic example input

```json
{
  "draft": "Total is EUR 1,400",
  "rubric": "Preserve computed values",
  "evidence": "Verified total EUR 1,040"
}
```

The example is a fixture, not an observed model result.
