# Context budgeting

Allocate tokens for instructions, output and records separately. Reserve output capacity before retrieval. The included packer uses word counts only to demonstrate selection; use the actual tokenizer for deployment.

## Verify

Run build_context with budget 1 and a long record: it returns empty. Compare actual tokens before model use.

[Related implementation or experiment](../aae/context.py)
