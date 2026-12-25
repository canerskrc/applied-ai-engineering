# Retrieval-augmented generation

**Source:** Patrick Lewis et al. (2020), [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401).

## Question and method

Can a generation model use retrieved external knowledge rather than relying exclusively on learned parameters? The paper combines a pretrained sequence-to-sequence generator with a dense Wikipedia index and compares two ways of conditioning generation on retrieved passages.

The authors reported improvements on several knowledge-intensive tasks, including open-domain question answering. Those are findings under their experimental conditions, not a universal result for arbitrary corpora or today’s models.

## Engineering consequence

Separate retrieval quality from generation quality. A poor answer may reflect missing evidence, weak ranking or unsupported generation. External documents also provide a mechanism for refreshing knowledge, but retrieval does not guarantee correct citations.

## Small exercise

```bash
python -m benchmarks.run
```

Compare overlap and BM25 on the same labeled fixture. Inspect missed queries before increasing candidate count. This experiment does not implement the paper's neural retriever, training procedure or generation objectives. It illustrates the retrieval evaluation needed before testing a generator.

A follow-up study would use held-out QA pairs, matched generation settings and an ablation with retrieval removed, reporting answer accuracy and source support separately.
