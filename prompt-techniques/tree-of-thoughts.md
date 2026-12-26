# Tree-of-Thoughts-style search

Propose bounded candidate states for an external search controller.

**Türkçe:** Harici arama denetleyicisi için sınırlı aday durumlar öner.

**Family:** Reasoning · **Level:** Advanced

## Method

Use this expansion call within a bounded external search: evaluate candidates deterministically where possible, prune, expand and stop at depth/branch budgets. A one-shot list of options is not Tree of Thoughts.

## Use when

Search or planning has meaningful branch choices and an evaluable state.

## Avoid when

A simple workflow solves the task or no reliable state evaluator exists.

## Evaluate

Compare solved tasks and explored states against greedy search at a fixed budget.

**Reference:** [Tree of Thoughts (Yao et al., 2023)](https://arxiv.org/abs/2305.10601)

## Prompt

```text
Given the current state {{state}}, goal {{goal}} and constraints {{constraints}}, propose at most three distinct next states. For each return state, action, constraint_violation and measurable score evidence. Do not choose a global winner or execute actions.
```

## Prompt (TR)

```text
Mevcut {{state}} durumu, {{goal}} hedefi ve {{constraints}} kısıtları için en fazla üç farklı sonraki durum öner. Her biri için state, action, constraint_violation ve ölçülebilir skor kanıtını döndür. Genel kazanan seçme veya eylem çalıştırma.
```

## Synthetic example input

```json
{
  "state": "One task allocated; 4 hours left",
  "goal": "Schedule two remaining independent tasks",
  "constraints": "Tasks need 2h and 1h; max total 4h"
}
```

The example is a fixture, not an observed model result.
