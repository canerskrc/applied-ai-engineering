# Chain-of-thought concepts / checkable work

Ask for concise, verifiable work rather than hidden reasoning traces.

**Türkçe:** Gizli düşünce zinciri yerine denetlenebilir kısa çözüm iste.

**Family:** Reasoning · **Level:** Core

## Method

Historically, chain-of-thought prompting used intermediate reasoning. In applications prefer concise external work, checkable evidence and deterministic calculations; do not require private reasoning or assume step-by-step instructions always help.

## Use when

A user or evaluator must verify the result.

## Avoid when

The model’s internal trace is requested or verbosity adds no value.

## Evaluate

Compare answer correctness and validity of exposed calculations to a direct-answer baseline.

**Reference:** [Chain-of-Thought Prompting (Wei et al., 2022)](https://arxiv.org/abs/2201.11903)

## Prompt

```text
Solve {{problem}}. Return the final answer, relevant formula or decision rule, explicit assumptions and a short verification. If arithmetic is required, show the inputs and result that can be checked. No unnecessary internal reasoning.
```

## Prompt (TR)

```text
{{problem}} problemini çöz. Nihai yanıtı, geçerli formül veya karar kuralını, açık varsayımları ve kısa doğrulamayı döndür. Aritmetik gerekiyorsa denetlenebilir girdileri ve sonucu göster. Gereksiz iç düşünce zinciri istemiyorum.
```

## Synthetic example input

```json
{
  "problem": "Estimate steady-state capacity for 1500 kg/h over 8 h."
}
```

The example is a fixture, not an observed model result.
