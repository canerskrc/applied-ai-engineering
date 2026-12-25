# Critique and revise

Review a draft against a rubric. Replace the variables with task-specific input before use.

**Inputs:** draft, rubric.

## Prompt

```text
Review {{draft}} against {{rubric}}. Report only identifiable defects with excerpts. Return a revised draft that fixes supported defects and preserves facts. Mark unresolved items separately.
```

## Small example

Input: Draft: 'Revenue rose 30%' with no figures; rubric: evidence required.

Expected behavior: Flag unsupported percentage; remove or attribute it rather than invent sources.

## Check before shipping

Compare preservation of facts before and after revision. Limit revisions outside the prompt.
