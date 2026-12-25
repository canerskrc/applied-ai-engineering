# Structured output

Validate an explicit output contract before downstream consumption.

```text
generated text -> parser -> schema -> validated object
```

## Minimal implementation

```python
from aae.structured import parse_record
record = parse_record('{"count":2}', {'count': int})
```

**Use:** Use when another component consumes model output.

**Trade-off:** JSON validity cannot establish semantic correctness or authorization.

**Verify:** Reject extra keys, booleans as integers and malformed JSON.

See the implementation in [aae](../aae/) and the suite in [tests](../tests/).
