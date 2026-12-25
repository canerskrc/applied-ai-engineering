# Grounded generation

The answer must be constrained to accessible evidence. Retrieve first, pack with source IDs, then call the model. For weak or absent evidence, permit an explicit abstention. Verify claim support after generation.

## Verify

Try the optional local RAG example with an unrelated query. The lexical no-hit branch abstains without an LLM call.

[Related implementation or experiment](../examples/local_rag.py)
