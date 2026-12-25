# Decision atlas

Start by writing down the required outcome, inputs, accuracy target, latency budget and acceptable failure. Choose the simplest architecture that can meet those constraints.

```mermaid
flowchart TD
    A[Define task and acceptance criteria] --> B{Deterministic rules suffice?}
    B -->|Yes| C[Code and tests]
    B -->|No| D{Need external or changing evidence?}
    D -->|Yes| E[Retrieval plus generation]
    D -->|No| F{Fixed multi-step path?}
    E --> F
    F -->|Yes| G[Workflow]
    F -->|No| H{Dynamic tool choice needed?}
    H -->|Yes| I[Bounded agent]
    H -->|No| J[Prompt plus model]
    C --> K[Evaluate against acceptance criteria]
    G --> K
    I --> K
    J --> K
```

The branches can be combined. For example, a predetermined workflow can retrieve policy and call a deterministic calculation tool. No agent is needed just because several components are involved.

| Decision | Start with | Change when |
| --- | --- | --- |
| Prompt vs. fine-tuning | Prompt and examples | Stable task behavior remains poor after evaluating data, prompts and constraints. |
| RAG vs. fine-tuning | RAG for changing, attributable facts | Fine-tuning for learned behavior or formatting; it is not a document store. |
| Single vs. multi-agent | Single bounded runtime | Independent tasks or distinct permissions justify coordination overhead. |
| Fixed vs. semantic chunks | Fixed baseline with source offsets | Retrieval errors show boundaries destroy critical meaning. |
| Lexical vs. dense search | Lexical baseline | Labeled misses demonstrate vocabulary or meaning mismatch; compare hybrid too. |
| Local vs. hosted model | Compare on the same tasks | Hardware, data locality, quality, availability or cost mandate a choice. |

## Worked decisions

- **Production capacity:** deterministic arithmetic, with a model only explaining verified numbers. [Case](../cases/production-capacity/README.md)
- **Policy question:** access-controlled retrieval plus grounding and abstention. [Case](../cases/banking-policy-assistant/README.md)
- **Incident review:** rule baseline and human triage before any dynamic action selection. [Case](../cases/incident-triage/README.md)

Record the alternatives, why the chosen approach is sufficient, and which observation would trigger reconsideration. Use the [architecture decision template](../templates/architecture-decision.md).
