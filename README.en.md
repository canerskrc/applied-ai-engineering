# Applied AI Engineering

**Learn AI. Build systems. Verify everything.**

An open learning and engineering lab for AI fundamentals, prompt/context design, reliable agents, forward deployed engineering and generative search. Learn the method, attempt the task, then compare and verify.

[Turkish README](README.md) · [Start here](START_HERE.md) · [Offline UI](docs/index.html) · [Learning paths](learning/README.md) · [Case lab](case-lab/README.md)

## Release 0.3.0

Nine tracks, 52 bilingual practice lessons, 40 synthetic case exercises, 74 retained bilingual prompt templates, 153 prior reference resources. Decision Atlas recommends learning and architecture pathways. Instructor mode exposes notes and reference solutions, not protected answer keys. The local UI includes a schema experiment, mock agent simulator, FDE release gate and deterministic GEO retrieval lab.

Open `docs/index.html` directly or serve:

```sh
python -m http.server 8000 --directory docs
```

Then open localhost:8000. Browser notes and completion are local self-assessments, not evaluated credentials.

```sh
python -m unittest discover -s tests -v
python -m examples.harness_demo
python -m examples.fde_pilot
python -m benchmarks.geo_retrieval
```

[Agent Lab](agent-lab/README.md) · [FDE](fde-engineering/README.md) · [GEO](geo-engineering/README.md) · [Prompt methods](prompt-techniques/README.md) · [RAG](rag-engineering/README.md) · [Evaluation](evaluation/README.md) · [Curriculum maintenance](curriculum/README.md)

Models and protocols evolve. Maintain primary sources, versioned fixtures, task-level benchmarks, explicit limitations and negative results. No future model behavior, ranking guarantee or production readiness is asserted. All new experiments are synthetic/mock or manual. See [validation](docs/validation.md).

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [License](LICENSE)
