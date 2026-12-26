# Structured output prompting

Write a precise output schema and validate it outside the model.

**Türkçe:** Kesin çıktı şeması tanımla ve model dışında doğrula.

**Family:** Foundation · **Level:** Core

## Method

The prompt communicates the contract. Use provider schema-constrained output where supported and an application validator for types, ranges and semantics.

## Use when

Downstream code consumes predictable structured data.

## Avoid when

A schema is mistaken for factual correctness or access control.

## Evaluate

Check valid parse rate, schema pass rate and field-level accuracy.

**Reference:** [OpenAI migration guide (structured output configuration)](https://platform.openai.com/docs/assistants/migration)

## Prompt

```text
Extract from {{record}} into exactly one JSON object conforming to {{schema}}. Use null for absent values. No extra keys or markdown fences. Preserve units; do not infer missing values.
```

## Prompt (TR)

```text
{{record}} kaydını {{schema}} şemasına uyan tam olarak bir JSON nesnesine çıkar. Eksik değerlerde null kullan. Fazladan anahtar veya Markdown çiti ekleme. Birimleri koru; eksik değerleri çıkarımla doldurma.
```

## Synthetic example input

```json
{
  "record": "Item A1, quantity 7, price absent",
  "schema": "{\"sku\":\"string\",\"quantity\":\"integer\",\"price\":\"number|null\"}"
}
```

The example is a fixture, not an observed model result.
