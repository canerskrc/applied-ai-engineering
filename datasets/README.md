# Data

All JSON files are original synthetic fixtures. Names and identifiers do not describe actual people, organizations or operations. The fixtures are distributed under the repository license.

- [retrieval.json](retrieval.json): 13 documents; 12 queries with binary relevance labels. Designed for teaching, not statistical generalization. Some gold documents have no shared terms with their queries.
- [cases.json](cases.json): small synthetic records for six business examples. Missing fields and duplicated IDs are intentional.

Keep evaluation data separate from prompt examples when measuring actual model behavior. Do not upload private customer records, policy documents or credentials in issues.

[Prompt variable example](prompt-example.json) is a synthetic input for the prompt renderer.
