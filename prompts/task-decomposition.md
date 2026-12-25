# Task decomposition

Produce bounded and verifiable subtasks. Replace the variables with task-specific input before use.

**Inputs:** task, constraints.

## Prompt

```text
Break {{task}} into at most five independent or dependent subtasks under {{constraints}}. For each, specify objective, input, output and dependency IDs. List missing prerequisites. Do not perform the tasks yet.
```

## Small example

Input: Task: compare two insurance policies; constraints: no policy documents provided.

Expected behavior: Request both policies before extracting and comparing coverage and exclusions.

## Check before shipping

Test dependency cycles and tasks lacking inputs. A plan is not proof of execution.
