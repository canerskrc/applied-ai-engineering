# Plan and execute

Generate a bounded plan for a separate executor.

**Türkçe:** Ayrı yürütücü için sınırlı plan üret.

**Family:** Reasoning · **Level:** Intermediate

## Method

Validate plan; execute through a separate runtime; revise only when a concrete prerequisite fails. Preserve a trace of decisions and evidence.

## Use when

Multi-stage tasks with dependencies and known tools.

## Avoid when

Simple direct tasks or unbounded autonomous execution.

## Evaluate

Test invalid dependencies, permission violations and plan completion.

## Prompt

```text
Plan {{goal}} subject to {{constraints}} and permitted capabilities {{capabilities}}. Return a list of steps with IDs, dependencies, inputs, expected outputs and approval_required. No execution.
```

## Prompt (TR)

```text
{{goal}} hedefini {{constraints}} kısıtları ve izinli {{capabilities}} ile planla. Kimlik, bağımlılık, girdi, beklenen çıktı ve approval_required içeren adım listesi döndür. Eylem çalıştırma.
```

## Synthetic example input

```json
{
  "goal": "Review a deployment report",
  "constraints": "Read-only; human review for rollout",
  "capabilities": "Retrieve report; parse metrics; summarize"
}
```

The example is a fixture, not an observed model result.
