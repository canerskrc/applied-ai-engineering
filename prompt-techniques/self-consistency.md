# Self-consistency sampling

Sample independent answers and aggregate externally.

**Türkçe:** Bağımsız yanıtları örnekle ve model dışında birleştir.

**Family:** Reasoning · **Level:** Advanced

## Method

Run this prompt multiple times in independent calls; normalize final answers and aggregate with a documented rule. Preserve disagreements and abstain on ties. This is a simplified answer-aggregation exercise, not the paper’s full decoding procedure.

## Use when

Several stochastic samples may help on answerable tasks.

## Avoid when

Latency or cost is tight, or errors are correlated. Agreement does not establish truth.

## Evaluate

Compare single-shot accuracy, majority-vote accuracy, ties, call count and cost on identical tasks.

**Reference:** [Self-Consistency (Wang et al., 2022)](https://arxiv.org/abs/2203.11171)

## Prompt

```text
Solve {{problem}} independently. Return JSON with answer, unit and a brief checkable rationale. Do not see or imitate answers from other trials.
```

## Prompt (TR)

```text
{{problem}} problemini bağımsız olarak çöz. answer, unit ve kısa denetlenebilir rationale alanlarıyla JSON döndür. Diğer denemelerin yanıtlarını görme veya taklit etme.
```

## Synthetic example input

```json
{
  "problem": "20% of 500 units?"
}
```

The example is a fixture, not an observed model result.
