# Lost in the Middle

**Source:** Nelson F. Liu et al. (2023), [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172).

## Question and method

The study moves relevant material to different positions in long inputs and evaluates models using multi-document QA and key-value retrieval. In the reported settings, performance tended to be better near context boundaries than when the relevant material appeared in the middle.

This does not establish that every current model has the same position sensitivity or that rearranging passages always fixes it.

## Small exercise

```bash
python -m examples.position_experiment --model YOUR_INSTALLED_MODEL
```

The optional script sends the same synthetic key-value records in three orders and checks exact-match answers. Repeat over seeds, model versions and lengths before drawing conclusions. The three-call exercise is not a reproduction of the paper and has no results recorded in this release.

## Engineering consequence

A context window is not equivalent to uniformly usable memory. Evaluate evidence order, distractor count, context length and answer quality on the workload you care about. Avoid replacing evidence selection with indiscriminate context expansion.
