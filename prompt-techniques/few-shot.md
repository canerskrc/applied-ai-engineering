# Few-shot prompting

Provide representative demonstrations of the desired behavior.

**Türkçe:** İstenen davranışı gösteren uygun örnekler ver.

**Family:** Foundation · **Level:** Core

## Method

Select diverse labeled examples, including boundary cases. Keep evaluation examples out of the prompt.

## Use when

Task-specific labels or output conventions need demonstration.

## Avoid when

Context is limited or examples duplicate the held-out set.

## Evaluate

Compare macro-F1, per-label errors and token cost to zero-shot.

**Reference:** [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

## Prompt

```text
Examples:
{{examples}}
Now classify {{input}} using only {{labels}}. Return a label and brief evidence. Do not learn new labels from the examples.
```

## Prompt (TR)

```text
Örnekler:
{{examples}}
Şimdi {{input}} girdisini yalnızca {{labels}} ile sınıflandır. Etiket ve kısa kanıt döndür. Örneklerden yeni etiket türetme.
```

## Synthetic example input

```json
{
  "examples": "Cannot sign in -> ACCESS; charged twice -> BILLING; vague issue -> UNKNOWN",
  "input": "My password reset link expired",
  "labels": "ACCESS, BILLING, UNKNOWN"
}
```

The example is a fixture, not an observed model result.
