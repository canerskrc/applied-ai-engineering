# Anti-patterns

Recurring mistakes, named here for convenience. The labels are editorial shorthand, not a formal taxonomy.

| Anti-pattern | Symptom | Better starting point |
| --- | --- | --- |
| God Prompt | One prompt owns parsing, policy, calculation, decisions and formatting. | Parse and calculate in code; use separate output contracts. |
| Agent Everywhere | Dynamic planning for tasks with a fixed route. | Use a workflow or deterministic code. |
| Blind RAG | Answers look plausible but relevant documents are absent. | Measure recall and inspect query-level misses. |
| Infinite Reflection | Revision loops without limits or objective acceptance. | Bound iterations and escalate uncertain cases. |
| Context Dumping | All records sent to the model regardless of relevance or permission. | Filter first; budget and preserve provenance. |
| Evaluation by Vibes | A few good screenshots are considered evidence. | Freeze labels and criteria; log failures. |
| Framework First | Framework choice precedes problem definition. | Design interfaces and a cheap baseline first. |
| Confidence Theater | A model's self-reported confidence becomes an accuracy metric. | Calibrate on labeled examples or report uncertainty explicitly. |
| Memory Hoarding | All messages stored forever and retrieved indiscriminately. | Set purpose, tenant scope, retention and deletion policy. |
| Silent Degradation | Cache results masquerade as current facts. | Return explicit DEGRADED status, source and age. |

## Before merging a new architecture

Can the baseline solve it? What happens when retrieval misses? Which component can change external state? What stops expensive loops? How do we know a change improved the system?

See the [failure lab](../failure-lab/README.md) for reproducible negative examples and the [decision atlas](../decision-atlas/README.md) for architecture selection.
