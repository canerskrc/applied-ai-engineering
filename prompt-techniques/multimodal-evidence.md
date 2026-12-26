# Multimodal evidence extraction

Extract visible fields from images or document pages with uncertainty.

**Türkçe:** Görsel veya belge sayfasındaki görünür alanları belirsizlikle çıkar.

**Family:** Grounding · **Level:** Intermediate

## Method

Attach the actual image via a vision-capable model. Source location and legibility are claims to verify against the image. Use OCR/structured extraction baseline where useful.

## Use when

The task relies on image or layout evidence.

## Avoid when

The model cannot see the attachment or the field is unreadable.

## Evaluate

Check field-level exact match, missingness and region accuracy.

## Prompt

```text
Inspect the attached page and the supplied {{fields}} with {{context}}. For each field return value, page/region, legibility and missing reason. Do not invent unreadable text. If no image is attached, return INPUT_MISSING.
```

## Prompt (TR)

```text
Ekli sayfayı {{fields}} ve {{context}} ile incele. Her alan için değer, sayfa/bölge, okunabilirlik ve eksik nedenini döndür. Okunamayan metni uydurma. Görsel ekli değilse INPUT_MISSING döndür.
```

## Synthetic example input

```json
{
  "fields": "invoice number, gross total, currency",
  "context": "Synthetic invoice; page 1"
}
```

The example is a fixture, not an observed model result.
