# Contributing

Start with an issue for large additions. A single useful example is preferable to a broad but untested tutorial.

## Accepted changes

A prompt should name its inputs and explain how it can fail. A pattern should show its trade-off and a test. A case should have synthetic or appropriately licensed data, a reproducible command and a baseline. A research note should cite the original work and distinguish replication from illustration.

## Writing

Use direct language. Define unfamiliar terms once. Delete claims that cannot be checked. Avoid marketing adjectives and invented scores. Prefer code that a reader can inspect in one sitting; do not remove essential validation just to reduce line count.

## Checks

```bash
python -m unittest discover -s tests -v
python tools/check_content.py
python -m benchmarks.run
```

Run affected examples. Include commands and observed outputs in the pull request. Do not claim a model test was executed if only a stub was used. Do not send secrets or private client records.

By submitting a contribution, you agree to license it under the repository's [MIT license](LICENSE).
