# ReAct

**Source:** Shunyu Yao et al. (2022 preprint; ICLR 2023), [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629).

## Question and method

The paper studies alternating model-generated reasoning with actions and observations from external environments. Its experiments cover question answering, verification and interactive decision tasks. The reported gains are task- and setup-specific.

## Engineering consequence

A runtime that accepts observations can update its plan rather than blindly following a one-shot prediction. The trade-off is extra calls, execution risk, errors between steps and more complicated termination. A controlled runtime must own tool permissions and budgets. Applications need structured decisions and evidence, not private reasoning traces.

## Small exercise

```bash
python -m examples.agent_demo
python -m benchmarks.agent_runtime
```

Replace the scripted policy with a model policy only after testing the runtime’s failure states. The provided demonstration tests the outer action-observation loop; it does not reproduce ReAct's prompting or benchmarks.

To compare a fixed workflow against an agent, hold the tools and tasks constant. Record success, tool count, denied actions, cost and latency. Measure failures and run multiple model trials.
