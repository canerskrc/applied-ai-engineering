# Role / task / context / constraints

Specify responsibility, success, input and boundaries.

**Türkçe:** Sorumluluk, başarı kriteri, girdi ve sınırları tanımla.

**Family:** Foundation · **Level:** Core

## Method

Separate task intent from presentation and non-negotiable constraints. A role may focus tone or expertise; it is not evidence or authorization.

## Use when

The task has explicit constraints and a reusable contract.

## Avoid when

A simple one-sentence request is sufficient.

## Evaluate

Check whether every output requirement is satisfied on a held-out sample.

**Reference:** [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

## Prompt

```text
Role: {{role}}. Task: {{task}}. Context: {{context}}. Constraints: {{constraints}}. Return {{output}}. If a required fact is absent, identify it rather than inventing it.
```

## Prompt (TR)

```text
Rol: {{role}}. Görev: {{task}}. Bağlam: {{context}}. Kısıtlar: {{constraints}}. Çıktı: {{output}}. Gerekli bilgi eksikse uydurmak yerine belirt.
```

## Synthetic example input

```json
{
  "role": "QA reviewer",
  "task": "Review acceptance criteria",
  "context": "Refund form requires a receipt",
  "constraints": "No policy assumptions",
  "output": "Testable criteria and gaps"
}
```

The example is a fixture, not an observed model result.
