# Tool request

Propose a validated tool action. Replace the variables with task-specific input before use.

**Inputs:** request, tools.

## Prompt

```text
Given {{request}} and the allowlisted {{tools}}, return either a tool name and JSON arguments, or CLARIFY with missing fields. Do not claim the tool ran. Never propose tools outside the allowlist.
```

## Small example

Input: Tool: multiply(rate:int,hours:int); request: capacity at 1500 kg/h for 8 hours.

Expected behavior: {"tool":"multiply","args":{"rate":1500,"hours":8}}

## Check before shipping

Validate name, argument schema, scope and approval outside the model.
