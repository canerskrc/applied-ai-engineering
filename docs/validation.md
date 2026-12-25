# Release verification

Local verification performed with Python 3.12.16.

- 40 unittest cases pass, including all 20 prompt card render checks, ranking metrics, runtime guards, mocked local adapter wiring, six synthetic cases and saved benchmark comparisons.
- Repository-relative Markdown links and basic skill metadata pass the content checker.
- All five cookbook scripts, the scripted agent, the case runner, failure labs, prompt renderer and three offline experiments execute.
- Recorded benchmark outputs are in [benchmarks/results](../benchmarks/results/).

The configured CI matrix covers Python 3.10, 3.11 and 3.12, but the GitHub-hosted workflow has not yet executed. Only Python 3.12.16 was exercised locally. Live Ollama inference, provider behavior, model accuracy, production concurrency, client-specific skill installation and external link availability were not tested. The position experiment is an optional study design, not a completed research replication.
