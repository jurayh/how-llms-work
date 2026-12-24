# How LLMs Work

**Read it live: https://jurayh.github.io/how-llms-work/**

Visual, interactive intuition for large language models — one chapter at a
time, each built around a single idea you can poke, drag and tap until it
clicks. About three minutes a chapter, phone-friendly, no math required,
depth behind a tap.

## Chapters

1. **[The Transformer](transformer/)** — how a model turns a sentence into a
   prediction of the next token. *Communicate → Compute → Repeat.* Six
   tappable steps: predict, vectors, attention (arcs / bars / matrix, with
   switchable heads), MLP, layers, answer.
2. **Tokenization** *(coming soon)* — why "unbelievable" is three pieces and
   "strawberry" is hard to spell.
3. **Training** *(coming soon)* — how next-token prediction over trillions of
   examples teaches grammar, facts and reasoning.
4. **Post-training** *(coming soon)* — SFT, RLHF, RLVR and rejection
   sampling: from autocomplete to assistant.
5. **Inference** *(coming soon)* — KV cache, context limits, temperature,
   speculative decoding.
6. **Agents** *(coming soon)* — tools, memory, RAG, evals: the model in a
   loop with the world.

## Running it

Every chapter is a single self-contained HTML file with no dependencies.
Open `index.html` in any browser, or serve the folder with any static host
(for example GitHub Pages: Settings → Pages → deploy from `main`, root).

## A note on the numbers

All numbers are hand-set illustrations, chosen to show the shape of each
mechanism and labelled as such. In a real model every vector, weight and
probability is learned from data, and features are distributed rather than
neatly labelled.

## Further reading

- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/)
  (Georgia Tech Polo Club) — a real GPT-2 running live in your browser, with
  your own text, temperature and sampling controls.
- [3Blue1Brown: Transformers](https://www.3blue1brown.com/lessons/gpt/) and
  [Attention, step by step](https://www.3blue1brown.com/lessons/attention/) —
  the best geometric intuition for embeddings and queries/keys/values.
- [LLM Visualization](https://bbycroft.net/llm) (Brendan Bycroft) — a 3D
  walkthrough of a tiny working GPT, down to individual matrix operations.
- Jay Alammar, [*The Illustrated Transformer*](https://jalammar.github.io/illustrated-transformer/)
  — the canonical diagram-first reference (2017 encoder–decoder design).
- Andrej Karpathy, [*Let's build GPT*](https://www.youtube.com/watch?v=kCc8FmEb1nY&pp=ugUEEgJlbtIHCQkgDAGHKiGM7w%3D%3D)
  — build the whole thing in code, from bigram baseline to multi-head attention.
- Sebastian Raschka, [*A Visual Guide to Attention Variants in Modern LLMs*](https://magazine.sebastianraschka.com/p/visual-attention-variants)
  — what changed since 2017: GQA, MLA, sliding-window and hybrid attention.
- Vaswani et al., *Attention Is All You Need* (2017) — https://arxiv.org/abs/1706.03762
