# Failure lab

Begin with a defect, reproduce it, add a guard and rerun the failing fixture. These tests target application behavior; they do not evaluate adversarial model robustness.

- [Hallucinated citation](hallucinated-citation.md) — A model cites a nonexistent source ID.
- [Scope leak](scope-leak.md) — An unrestricted corpus contains private records.
- [Agent loop](agent-loop.md) — A policy repeatedly calls the same tool.
- [Schema violation](schema-violation.md) — A model returns boolean where an integer is required.
- [Tool permissions](tool-permissions.md) — A policy requests a tool outside its registry.
