# Task decomposition

Produce a bounded plan with independently verifiable tasks.

**Türkçe:** Bağımsız doğrulanabilir alt görevlerle sınırlı plan üret.

**Family:** Reasoning · **Level:** Core

## Method

Validate the plan for dependencies, feasibility and stopping conditions before execution.

## Use when

The problem contains separable subproblems.

## Avoid when

The request can be answered directly.

## Evaluate

Check DAG acyclicity, task coverage and missing input detection.

## Prompt

```text
Decompose {{goal}} under {{constraints}} into at most five tasks. For each give ID, needed input, output contract and dependencies. Identify missing prerequisites. Do not execute any task.
```

## Prompt (TR)

```text
{{goal}} hedefini {{constraints}} altında en fazla beş göreve böl. Her biri için kimlik, gerekli girdi, çıktı sözleşmesi ve bağımlılıkları ver. Eksik önkoşulları belirle. Görevleri çalıştırma.
```

## Synthetic example input

```json
{
  "goal": "Compare two synthetic insurance records",
  "constraints": "No data assumptions; preserve currency"
}
```

The example is a fixture, not an observed model result.
