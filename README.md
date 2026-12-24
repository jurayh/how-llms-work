# How LLMs Work

**Read it live: https://jurayh.github.io/how-llms-work/**

A field guide to large language models: visual, interactive intuition, one
chapter at a time. A short tour first, then a deep-dive appendix. Every
knob on every page is yours to turn. About three minutes a chapter,
phone-friendly, no math required, depth behind a tap.

## Chapters

1. **[Neural Networks](neural-networks/)**: the machine under everything.
   *Weigh → Bend → Learn.* Neurons and weights with live knobs, feed-forward
   curve fitting, activations, gradient descent with a learning-rate dial,
   backpropagation step by step, and embeddings. Appendix: normalization,
   initialization and optimizers, overfitting, and where each piece lives
   inside a Transformer.
2. **[The Transformer](transformer/)**: how a model turns a sentence into a
   prediction of the next token. *Communicate → Compute → Repeat.* Six
   tappable steps: predict, vectors, attention (arcs / bars / matrix, with
   switchable heads), MLP, layers, answer. Plus an intuition lab (logit lens guess-sharpening, break-the-machine ablations, induction-head copying, two kinds of knowledge) and a deep-dive appendix:
   the full blueprint diagram (modern vs. 2017, tap any block), tensors
   and shapes with model presets and a context-length knob, multi-head
   attention and softmax sharpness, activation curves (ReLU / GELU / SiLU,
   SwiGLU), encoder vs. decoder families, and a KV-cache stepper with a
   cost calculator (context × KV heads × batch).
3. **[Tokenization](tokenization/)**: why "unbelievable" is three pieces and
   "strawberry" is hard to spell. *Chop → Count → Pay.* Six steps with a
   try-your-own-text box, vocabulary-size dial, a runnable BPE merge
   stepper, language costs, and a bill calculator; appendix on the BPE
   algorithm, vocabulary economics, tokenizer family, special tokens and
   chat templates, and glitch tokens.
4. **[Training](training/)**: guess, grade, nudge. Loss, gradients,
   batches, epochs, learning-rate schedules and scaling laws.
5. **Post-training** *(coming soon)*: SFT, RLHF, RLVR and rejection
   sampling: from autocomplete to assistant.
6. **Inference** *(coming soon)*: KV cache, context limits, temperature,
   speculative decoding.
7. **Agents** *(coming soon)*: tools, memory, RAG, evals: the model in a
   loop with the world.

## Running it

Every chapter is a single self-contained HTML file with no dependencies.
Open `index.html` in any browser, or serve the folder with any static host
(for example GitHub Pages: Settings → Pages → deploy from `main`, root).

## A note on the numbers

Tour numbers are hand-set illustrations, chosen to show the shape of each
mechanism and labelled as such; appendix numbers use real model dimensions
(GPT-2 small, Llama-2 7B). In a real model every vector, weight and
probability is learned from data, and features are distributed rather than
neatly labelled.

## Companion notebook

**[PyTorch intuition lab](notebooks/pytorch-intuition.ipynb)**: a runnable
notebook in the Karpathy style (micrograd, makemore, nanoGPT): build it
tiny, print the shapes, break it on purpose. Autograd, one neuron,
training the ring, embeddings, attention in ten lines, and a tiny
language model end to end. Also as a [page](notebooks/).

## Further reading

- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/)
  (Georgia Tech Polo Club): a real GPT-2 running live in your browser, with
  your own text, temperature and sampling controls.
- [3Blue1Brown: Transformers](https://www.3blue1brown.com/lessons/gpt/) and
  [Attention, step by step](https://www.3blue1brown.com/lessons/attention/):
  the best geometric intuition for embeddings and queries/keys/values.
- [LLM Visualization](https://bbycroft.net/llm) (Brendan Bycroft): a 3D
  walkthrough of a tiny working GPT, down to individual matrix operations.
- Jay Alammar, [*The Illustrated Transformer*](https://jalammar.github.io/illustrated-transformer/)
  The canonical diagram-first reference (2017 encoder–decoder design).
- Andrej Karpathy, [*Let's build GPT*](https://www.youtube.com/watch?v=kCc8FmEb1nY&pp=ugUEEgJlbtIHCQkgDAGHKiGM7w%3D%3D)
  Build the whole thing in code, from bigram baseline to multi-head attention.
- Sebastian Raschka, [*A Visual Guide to Attention Variants in Modern LLMs*](https://magazine.sebastianraschka.com/p/visual-attention-variants)
  What changed since 2017: GQA, MLA, sliding-window and hybrid attention.
- Vaswani et al., *Attention Is All You Need* (2017): https://arxiv.org/abs/1706.03762
- University decks this guide borrows its patterns from: Stanford CS224N
  Lecture 8 (self-attention recipe), Princeton COS 484 Lecture 9
  (encoder/decoder build-up), UC Berkeley Scalable AI Lecture 2 (notation
  and shapes), Stanford CS336 Lecture 3 (2017 vs. modern block), CMU
  11-711 on decoding and Stanford MS&E 319 Lecture 5 (KV cache), MIT
  6.5940 Lecture 12 (variants by what they save), and Harvard's
  *Annotated Transformer*.
