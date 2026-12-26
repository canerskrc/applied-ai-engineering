# ReAct-style action selection

Select the next bounded action from validated observations.

**Türkçe:** Doğrulanmış gözlemlerden sınırlandırılmış bir sonraki eylemi seç.

**Family:** Reasoning · **Level:** Advanced

## Method

External controller validates one action, executes permitted tools, appends observations and repeats until final, deadline or budget. This example exposes action and evidence, not private reasoning traces; it is an adaptation, not a reproduction.

## Use when

Next action depends on observations.

## Avoid when

Fixed pipelines or unauthorized side effects.

## Evaluate

Measure task success, denied tool calls, stop rate and actions per task.

**Reference:** [ReAct (Yao et al., 2022)](https://arxiv.org/abs/2210.03629)

## Prompt

```text
Goal: {{goal}}. Allowed tools: {{tools}}. Observations: {{observations}}. Return one JSON action proposal {"tool":...,"args":...} or {"final":...}. Use only allowed names, valid arguments and observed facts. Do not claim execution.
```

## Prompt (TR)

```text
Hedef: {{goal}}. İzinli araçlar: {{tools}}. Gözlemler: {{observations}}. Bir JSON eylem önerisi {"tool":...,"args":...} veya {"final":...} döndür. Yalnızca izinli isim, geçerli argüman ve gözlemlenmiş bilgileri kullan. Çalıştırma iddia etme.
```

## Synthetic example input

```json
{
  "goal": "Compute 1500 kg/h for 8 hours",
  "tools": "capacity(rate:int,hours:int), read-only",
  "observations": "No calls yet"
}
```

The example is a fixture, not an observed model result.
