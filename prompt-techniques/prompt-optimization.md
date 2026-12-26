# Prompt optimization / A-B testing

Design a controlled comparison of prompt candidates.

**Türkçe:** Prompt adaylarının kontrollü karşılaştırmasını tasarla.

**Family:** Optimization · **Level:** Advanced

## Method

Keep model version, settings and dataset fixed. For automated optimization (such as DSPy), tune on development examples and evaluate once on a held-out set. This card creates a plan, not an optimizer.

## Use when

Variants and a reliable objective are available.

## Avoid when

Only demonstrations or screenshots are used as evidence.

## Evaluate

Report measured deltas, costs and per-class regressions with sample size.

**Reference:** [DSPy (Khattab et al., 2023)](https://arxiv.org/abs/2310.03714)

## Prompt

```text
For {{variants}} and task {{task}}, use dataset specification {{dataset}} to design a blinded evaluation. Define primary metric, secondary metrics, failure taxonomy, holdout separation and cost limits before running. Return plan and acceptance criteria, not scores.
```

## Prompt (TR)

```text
{{variants}} ve {{task}} için {{dataset}} veri tanımıyla kör değerlendirme tasarla. Çalıştırmadan önce ana metrik, ikincil metrikler, hata sınıfları, holdout ayrımı ve maliyet sınırlarını belirle. Skor değil plan ve kabul kriteri döndür.
```

## Synthetic example input

```json
{
  "variants": "A: direct; B: few-shot",
  "task": "Ticket routing",
  "dataset": "60 labeled examples; split by support topic"
}
```

The example is a fixture, not an observed model result.
