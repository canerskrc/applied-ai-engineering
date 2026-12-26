# Query rewriting and expansion

Produce search variants without changing the underlying question.

**Türkçe:** Anlamı değiştirmeden alternatif arama sorguları üret.

**Family:** Grounding · **Level:** Intermediate

## Method

Execute each variant with the same scope; fuse candidate IDs. Evaluate whether expansion improves recall without lowering precision excessively.

## Use when

Lexical misses or domain vocabulary mismatches are measured.

## Avoid when

Entity or date changes would distort the query.

## Evaluate

Compare baseline and expanded Recall@k, nDCG and candidate count on held-out labels.

## Prompt

```text
Rewrite {{query}} into at most three search queries using {{domain_terms}}. Preserve named entities, time range, negations and intent. Return JSON array of search strings. Do not answer the question or guess extra facts.
```

## Prompt (TR)

```text
{{query}} sorgusunu {{domain_terms}} kullanarak en fazla üç arama sorgusuna dönüştür. Varlıkları, tarih aralığını, olumsuz ifadeleri ve amacı koru. JSON arama dizisi döndür. Soruyu yanıtlamadan, ek gerçek uydurmadan dur.
```

## Synthetic example input

```json
{
  "query": "restore snapshots after data loss",
  "domain_terms": "backup, recovery, disaster recovery"
}
```

The example is a fixture, not an observed model result.
