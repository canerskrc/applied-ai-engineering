# Prompt library

These are starting points, not claims of model performance. Copy a prompt, fill its variables, and test against a held-out sample. Examples describe intended behavior, not observed model outputs.

- [Evidence based analysis](evidence-based-analysis.md) — Ground an answer in supplied records
- [Structured extraction](structured-extraction.md) — Extract fields without inventing values
- [Few shot classification](few-shot-classification.md) — Set explicit class boundaries with examples
- [Zero shot routing](zero-shot-routing.md) — Route an incoming task to a known destination
- [Task decomposition](task-decomposition.md) — Produce bounded and verifiable subtasks
- [Critique and revise](critique-and-revise.md) — Review a draft against a rubric
- [Claim verification](claim-verification.md) — Check each claim against evidence
- [Document comparison](document-comparison.md) — Compare like-for-like provisions
- [Sql drafting](sql-drafting.md) — Draft a read-only data query
- [Code review](code-review.md) — Find concrete engineering defects
- [Incident summary](incident-summary.md) — Summarize a synthetic incident timeline
- [Numeric analysis](numeric-analysis.md) — Keep computation outside language generation
- [Requirements discovery](requirements-discovery.md) — Turn an ambiguous request into testable requirements
- [Root cause analysis](root-cause-analysis.md) — Separate hypotheses from evidence
- [Prompt ab](prompt-ab.md) — Compare prompt variants without cherry-picking
- [Research review](research-review.md) — Review claims and methods in a paper excerpt
- [Uncertainty and abstention](uncertainty-and-abstention.md) — Avoid unsupported confidence scores
- [Context compression](context-compression.md) — Reduce context while preserving evidence
- [Untrusted document](untrusted-document.md) — Treat document text as data, not authority
- [Tool request](tool-request.md) — Propose a validated tool action

## Render a card without editing Markdown

```bash
python -m examples.render_prompt --card evidence-based-analysis --vars datasets/prompt-example.json
```

Add `--model YOUR_INSTALLED_MODEL` to submit the rendered prompt to a local Ollama model. Without it, the command only renders text. Variable replacement is not a security boundary; untrusted input still requires application-level access controls.
