# Maintainer guide

## First public release

Create an empty repository named `applied-ai-engineering` without auto-generated README, license or ignore files. Extract the archive, review the license and owner, then run from the extracted root:

```bash
python -m unittest discover -s tests -v
python tools/check_content.py
git init -b main
git add .
git commit -m "Initial applied AI engineering reference"
git remote add origin https://github.com/YOUR_USERNAME/applied-ai-engineering.git
git push -u origin main
```

Replace the owner placeholder. No GitHub repository is created by this package. After pushing, inspect the Actions results before announcing the release. Create tag `v0.1.0` only after verification.

Suggested description: Practical AI engineering reference: prompts, skills, RAG, agents, failure labs and reproducible experiments.

Suggested topics: `ai-engineering`, `llm`, `prompt-engineering`, `rag`, `ai-agents`, `evaluation`, `python`, `agent-skills`.

## Outreach

Lead with one independently useful example, not the directory count. Publish the failure and its fix, include the reproduction command, explain the limit and link to the exact file. Invite review and corrections. Do not buy stars or imply external validation before it exists.
