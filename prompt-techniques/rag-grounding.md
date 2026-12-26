# Retrieval-grounded prompting

Answer only from retrieved evidence and preserve citations.

**Türkçe:** Yalnızca getirilen kanıttan yanıt ver ve kaynak kimliklerini koru.

**Family:** Grounding · **Level:** Core

## Method

Configure retrieval and scope filters outside the model; pass ranked evidence to the generation prompt and verify claims independently.

## Use when

Answers depend on changing or attributable external data.

## Avoid when

The model is allowed to infer missing policy or private data.

## Evaluate

Measure recall separately from claim support and abstention.

**Reference:** [Retrieval-Augmented Generation (Lewis et al., 2020)](https://arxiv.org/abs/2005.11401)

## Prompt

```text
Question: {{question}}. Authorized records: {{records}}. Answer only from those records. Cite an ID for every material claim. Report conflicts and effective dates. If unsupported, return ABSTAIN and needed evidence.
```

## Prompt (TR)

```text
Soru: {{question}}. Yetkilendirilmiş kayıtlar: {{records}}. Yalnızca bu kayıtlardan yanıtla. Her önemli iddia için kimlik ver. Çelişkileri ve geçerlilik tarihlerini bildir. Destek yoksa ABSTAIN ve gerekli kanıtı döndür.
```

## Synthetic example input

```json
{
  "question": "Can a refund exception be granted without a receipt?",
  "records": "P1: Refunds require receipts; no exception mentioned."
}
```

The example is a fixture, not an observed model result.
