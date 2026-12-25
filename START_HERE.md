# Start here

Pick a path according to the problem rather than reading the repository in order.

## I have 15 minutes

1. Read the [decision atlas](decision-atlas/README.md).
2. Copy a prompt from the [library](prompts/README.md) and run it with synthetic inputs.
3. Compare its output with the expected behavior.

## I have 30 minutes

1. Run `python -m examples.run_cases`.
2. Read a [case](cases/README.md) and inspect its source.
3. Change a synthetic fixture; predict the result, then rerun the command.

## I build AI software

1. Read [patterns](patterns/README.md) and choose one that fits the task.
2. Run `python -m examples.failure_lab`; look at the guard implementation.
3. Run `python -m benchmarks.run` and examine missed queries.
4. Read the relevant [evaluation](evaluation/README.md) and [production](production/README.md) notes before connecting a model.

## I want to contribute

Use the [contribution guide](CONTRIBUTING.md). Add a failing test, an unexpected result or a small reproducible example. A pull request does not need to be large to be useful.
