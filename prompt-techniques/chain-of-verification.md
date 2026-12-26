# Chain-of-Verification (CoVe)

Generate factual verification questions for a separate evidence check.

**Türkçe:** Ayrı kanıt doğrulaması için kontrol soruları oluştur.

**Family:** Grounding · **Level:** Advanced

## Method

Draft first. Use this prompt to generate verification questions. Answer questions in separate calls from independent evidence, without showing the original draft where feasible. Produce a final answer using the verified claims only; abstain on unsupported claims.

## Use when

Compound factual answers need claim-level verification.

## Avoid when

No independent evidence is available or calls are too expensive.

## Evaluate

Measure claim support before/after, unsupported-claim rate and cost; do not assume self-check proves facts.

**Reference:** [Chain-of-Verification (Dhuliawala et al., 2023)](https://arxiv.org/abs/2309.11495)

## Prompt

```text
Given the draft {{draft}}, list at most five atomic factual verification questions. For each give claim ID and needed evidence. Do not answer the questions, revise the draft or infer a verdict yet.
```

## Prompt (TR)

```text
{{draft}} taslağı için en fazla beş atomik olgu doğrulama sorusu oluştur. Her biri için iddia kimliği ve gereken kanıtı belirt. Soruları henüz yanıtlamadan, taslağı revize etmeden ve karar çıkarmadan dur.
```

## Synthetic example input

```json
{
  "draft": "Backups are retained for 90 days. Recovery is tested monthly."
}
```

The example is a fixture, not an observed model result.
