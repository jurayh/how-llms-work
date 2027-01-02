# How LLMs Work

**Read it live: https://jurayh.github.io/how-llms-work/**

A field guide to large language models: visual, interactive intuition, one
chapter at a time. A short tour first, then a deep-dive appendix. Every
knob on every page is yours to turn. About three minutes a chapter,
phone-friendly, math when it earns its place, depth behind a tap. The home page also
has an interactive timescale from 1943 threshold neurons to modern
reasoning models, with story spacing, real time, era zooms and thread
filters.

## Chapters

0. **[Math Foundations](math/)**: chance, counted honestly.
   *Count → Weigh → Surprise.* Probability distributions (categorical,
   Bernoulli, binomial, uniform, normal, log-normal, exponential, Poisson,
   Beta, Dirichlet), PMF versus PDF versus CDF, sampling methods, Bayes and
   the chain rule, log probability, logits and softmax, temperature,
   cross-entropy in bits and nats, perplexity, entropy, KL and mutual
   information, vectors and cosine, gradients and curvature, estimation
   noise and confidence intervals. Lab: distribution explorer with
   sample-many histograms, entropy/KL explorer, eval-noise simulator.
1. **[Neural Networks](neural-networks/)**: the machine under everything.
   *Weigh → Bend → Learn.* Neurons and weights with live knobs, feed-forward
   curve fitting, activations, gradient descent with a learning-rate dial,
   backpropagation step by step, and the bridge to embeddings. The train-it-yourself playground shows the decision boundary beside the actual network diagram, with live weights, biases and activations. Appendix: normalization,
   initialization and optimizers, overfitting, and where each piece lives
   inside a Transformer.
2. **[Embeddings](embeddings/)**: how symbols become places.
   *Lookup → Locate → Contextualize.* Token ids, one-hot vectors, embedding
   tables as the first learned layer, word2vec and negative sampling,
   geometry and analogies, static versus contextual representations, tied
   output heads, history, numbers, and a real tiny embedding-training lab.
3. **[The Transformer](transformer/)**: how a model turns a sentence into a
   prediction of the next token. *Communicate → Compute → Repeat.* Six
   tappable steps: predict, vectors, attention (arcs / bars / matrix, with
   switchable heads), MLP, layers, answer. Plus an intuition lab (logit lens guess-sharpening, break-the-machine ablations, induction-head copying, two kinds of knowledge) and a deep-dive appendix:
   the full blueprint diagram (modern vs. 2017, tap any block), tensors
   and shapes with model presets and a context-length knob, multi-head
   attention and softmax sharpness, activation curves (ReLU / GELU / SiLU,
   SwiGLU), encoder vs. decoder families, and a KV-cache stepper with a
   cost calculator (context × KV heads × batch). Architecture field marks
   compare GPT-2 XL, Llama 3.1 8B, Qwen3 8B and DeepSeek V3 on the same
   axes, with a KV-cache-per-token calculator for context, batch, precision
   and GPU budget.
4. **[Tokenization](tokenization/)**: why "unbelievable" is three pieces and
   "strawberry" is hard to spell. *Chop → Count → Pay.* Six steps with a
   try-your-own-text box, vocabulary-size dial, a runnable BPE merge
   stepper, language costs, and a bill calculator; appendix on the BPE
   algorithm, vocabulary economics, tokenizer family, special tokens and
   chat templates, and glitch tokens.
5. **[Training](training/)**: guess, grade, nudge. Loss, gradients,
   batches, epochs, learning-rate schedules and scaling laws.
6. **[Multimodal](multimodal/)**: the world becomes tokens.
   *Sense → Tokenize → Align.* Image patches and ViTs versus CNN locality,
   spectrograms and codec tokens, video token explosion, CLIP contrastive
   alignment, the canonical encoder-projector-LLM diagram plus native
   unified models, diffusion versus autoregressive generation, grounding
   and hallucination, with an image patcher, a CLIP matching lab and a
   modality token-budget calculator.
7. **[Post-training](post-training/)**: pretraining teaches language,
   post-training teaches behavior. *Imitate → Prefer → Verify.* Base
   versus tuned, SFT masking and format, preference pairs and reward
   models, RLHF with PPO and a KL leash, DPO margins, RLVR and GRPO
   group advantages, method comparison table with era chips, LoRA and
   QLoRA arithmetic, reward hacking, sycophancy, dataset engineering
   and evaluation.
8. **[Inference](inference/)**: reading is fast, writing is serial.
   *Prefill → Cache → Decode.* Request lifecycle, prefill and TTFT, decode
   bandwidth, KV paging and prefix caching, continuous batching, sampling
   and structured output, speculative decoding, quantization, kernels,
   parallelism, disaggregation and cost per million tokens, with timeline,
   prefix-cache, batching, speculation and memory-fit calculators.

9. **[Reasoning](reasoning/)**: the answer is cheap, thinking is the
   budget. *Think → Check → Choose.* Scratchpad serial compute,
   chain-of-thought, self-consistency voting, search with outcome and
   process verifiers, training reasoning traces (SFT, STaR, distillation,
   RLVR), test-time compute scaling, faithfulness and overthinking, with
   pass@k, thinking-budget, search-size and verifier-threshold calculators, plus reasoning effort (low/medium/high/xhigh/adaptive), thinking-token costs, routing, overthinking, and provider parameter caveats.
10. **[Agents](agents/)**: the model proposes, the world disposes. *Act → Observe → Verify.* Tool loops, ReAct planning, schemas and MCP, memory and RAG, guardrails and sandboxes, traces, evals, failure taxonomy, and reliability compounding, with a shared tested reliability and cost calculator. The model in a
   loop with the world.
11. **[State of LLMs](state-of-llms/)**: a date-stamped December 2026 snapshot of model families, access, evidence quality and tradeoffs. *Compare → Contextualize → Choose.*
12. **[Systems](systems/)**: tensors, GPUs, roofline, training-step anatomy, memory budgets, precision, parallelism, kernels, MFU and local-model fit. *Move → Multiply → Synchronize.*
13. **[Evaluation](evaluation/)**: construct validity, datasets and contamination, metrics, judges, harness fairness, statistics, agent traces, safety, online feedback and benchmark lifecycle. *Measure → Compare → Decide.*

**Interlude: [Core ML](core-ml/)** (between Chapters 1 and 2): supervised,
self-supervised, unsupervised and reinforcement paradigms, features and
labels, train/validation/test splits and leakage, epoch/batch/step identity,
bias-variance, regularization, confusion-matrix metrics, parameters versus
hyperparameters. *Data → Objective → Generalize.*

**Interludes: [Data](data/) and [Pretraining](pretraining/)** (between Chapters 4
and 5): sources, cleaning, deduplication, mixture design, record formats
across pretraining, mid-training, SFT, preference and RLVR, synthetic data
and provenance; then the next-token task, shifted labels, packing, scale
arithmetic, annealing and base models. *Source → Clean → Mix* and
*Predict → Pack → Anneal.*

**Interlude: [Principles Atlas](principles/)** (between Chapters 6 and 7): seven principles across the
whole guide: representation, composition, inductive bias, optimization,
generalization, scale and uncertainty, each shown in neural networks,
embeddings, Transformers and training, plus causal chain, architectural
bias, failure museum and scale ladder.

## One-pagers

Printable one-page summaries live in [one-pagers/](one-pagers/): one per
chapter (00 to 16 plus Core ML, Data, Pretraining, Principles and Interpretability), an index, and a master sheet for the
whole guide. Each sheet opens with a visual spine diagram and four mini diagrams, designed to scan in 10 seconds, 1 minute, or 5 minutes. Each chapter page links its own one-pager under the breadcrumb.

## Quiz

Concept questions live in [quiz/](quiz/): 95 multiple-choice questions, three to six per
chapter plus Core ML, Data, Pretraining and Principles, testing mechanisms, tradeoffs and
calculations rather than trivia. Choose all chapters, the first chapters up to
a point, a coherent range, custom chapters, or only questions missed before.
Learn mode gives hints and immediate explanations; test mode scores at the
end. Every explanation points to the concrete guide section and the chapter
one-pager. Validate the bank with `node tools/test-quiz.mjs`.

## Running it

Every chapter is a single self-contained HTML file with no dependencies.
Open `index.html` in any browser, or serve the folder with any static host
(for example GitHub Pages: Settings → Pages → deploy from `main`, root).

## A note on the numbers

Tour numbers are hand-set illustrations, chosen to show the shape of each
mechanism and labeled as such; appendix numbers use real model dimensions
(GPT-2 small, Llama-2 7B). In a real model every vector, weight and
probability is learned from data, and features are distributed rather than
neatly labeled.

## Companion notebook

**[PyTorch intuition lab](notebooks/pytorch-intuition.ipynb)**: a runnable
notebook built as a ladder from scalars to a tiny GPT: build it
tiny, print the shapes, break it on purpose. Part 0 is a PyTorch primer:
tensors, broadcasting, autograd, modules, the training loop, DataLoader,
saving, seeds, devices and debugging. Math steps cover
torch.distributions sampling and log_prob, empirical versus true means,
ancestral sampling, temperature, cross-entropy, perplexity, KL and
reparameterized versus score-function gradients. Then 32 builds: autograd,
one neuron, training the ring, loss, embeddings, attention and multi-head
shapes, a tiny language model, RMSNorm, residuals, depth versus width,
KV cache equivalence, sampling, BPE merges, image patches and CLIP-style
alignment. Executed end to end on CPU with outputs saved. Also as a
[page](notebooks/), a guided [lab follow-through](notebooks/lab/), and in
[Google Colab](https://colab.research.google.com/github/jurayh/how-llms-work/blob/main/notebooks/pytorch-intuition.ipynb).

## Contributing and review

Interactive calculators and challenges follow one shared pattern: a pure
model function drives the diagram, the telemetry/readout strip and the
challenge grade, with assumptions stated beside it and hand-set numbers
labeled. Models live inline between MODEL markers because pages are
self-contained; `node tools/test-models.mjs` extracts the exact page code
and asserts hand-computed values, ordering and finite outputs. See
[tools/README.md](tools/README.md).

Before shipping, run the dual-review checklist in tools/README.md: a fact
reviewer who reads model and copy, a design reviewer who sees only
screenshots at reader size, and a headless gate that fails on runtime
errors, NaN or placeholder readouts, callouts off canvas, steps hidden
under sticky bars, or a challenge already solved on arrival. At most two
labels are emphasized per tour step; the rest dims.

Visualization inspiration: [Visualize](https://aaryan1524.github.io/Visualize/)
and its [repository](https://github.com/Aaryan1524/Visualize) (MIT). Its
single tested model, live telemetry, step rail, variant-plus-challenge
cards and dual review shaped the upgrades above. It is desktop-first with
large lesson files; this guide stays phone-first and light, with original
implementation throughout.

## Further reading

Each chapter page ends with the same two shelves. Links below are the curated set.

For an ordered route beyond this guide, see Sebastian Raschka’s [A Learning Path for AI and LLMs](https://sebastianraschka.com/start-here/) and his [LLM Glossary](https://sebastianraschka.com/glossary/).

### Chapter 0: Math Foundations

**Keep exploring**

- [Seeing Theory](https://seeing-theory.brown.edu/) (Interactive, Brown University): Visual probability and statistics, from distributions to Bayesian inference. Archived but working.
- [Bayes theorem, the geometry of changing beliefs](https://www.3blue1brown.com/lessons/bayes-theorem/) (Video, 3Blue1Brown): Priors, evidence and posteriors as geometry.
- [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/itila/book.html) (Book, David MacKay, free online): Entropy, compression, Bayesian inference and neural networks as one subject.
- [torch.distributions](https://docs.pytorch.org/docs/stable/distributions.html) (Docs, PyTorch): Categorical, Bernoulli, Normal, Beta and Dirichlet with sample, rsample, log_prob and entropy.
- [makemore](https://github.com/karpathy/makemore) (Code, Andrej Karpathy): Character language models with negative log likelihood made concrete.

**Landmark papers**

- **1948**, [A Mathematical Theory of Communication](http://jontallen.ece.illinois.edu/uploads/537.F18/Papers/OLD/Shannon48.pdf), Claude Shannon. Entropy, bits, redundancy and capacity. *How to read it:* Introduction and the entropy sections, then the n-gram examples.
- **1951**, [On Information and Sufficiency](https://doi.org/10.1214/aoms/1177729694), Kullback and Leibler. The divergence pricing a wrong belief. *How to read it:* Definition and discrimination interpretation.
- **1957**, [Information Theory and Statistical Mechanics](https://doi.org/10.1103/PhysRev.106.620), E. T. Jaynes. Maximum entropy and why softmax has its shape. *How to read it:* Opening argument and partition function.
- **2014**, [Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114), Kingma and Welling. Reparameterization made Gaussian sampling differentiable. *How to read it:* Section 2 estimator derivation.
- **2015**, [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531), Hinton, Vinyals and Dean. Temperature-softened teacher distributions. *How to read it:* Sections 1 to 2.

### Chapter 1: Neural Networks

**Keep exploring**

- [TensorFlow Playground](https://playground.tensorflow.org/) (Interactive, Google): Train tiny networks in the browser and watch features, depth and learning rate change the decision boundary.
- [Neural Networks](https://www.3blue1brown.com/lessons/neural-networks/) (Video, 3Blue1Brown): The clearest geometric account of neurons, gradient descent and backpropagation.
- [Neural Networks and Deep Learning](https://neuralnetworksanddeeplearning.com/) (Book, Michael Nielsen): A free book that derives backpropagation slowly, with code and exercises. Start with Chapters 1 and 2.
- [Backpropagation, Intuitions](https://cs231n.github.io/optimization-2/) (Course notes, Stanford CS231n): The chain rule as local gradients flowing through a computation graph, with worked examples.
- [micrograd](https://github.com/karpathy/micrograd) (Code, Andrej Karpathy): Build a tiny autograd engine and a neural network library from scratch.
- [Multilayer Perceptrons](https://d2l.ai/chapter_multilayer-perceptrons/index.html) (Book, Dive into Deep Learning): Activations, initialization, dropout and training, with runnable PyTorch code.
- [Understanding Neural Network, Visually](https://visualrambling.space/neural-network/) (Interactive, Visual Rambling): A visual-first walk through neurons, layers and learning.
- [Neural Networks: A Visual Introduction](https://mlu-explain.github.io/neural-networks/) (Interactive, MLU-Explain): Computational graphs, activations, step-by-step backpropagation and a trainable network.
- [The Hundred-Page Language Models Book](https://www.thelmbook.com/) (Book, Andriy Burkov): A compact end-to-end tour from counts to modern decoders. Credit for the generational-scoreboard idea; this site uses its own examples and wording.
- [Understanding LLMs from Scratch Using Middle School Math](https://v2.towardsdatascience.com/understanding-llms-from-scratch-using-middle-school-math-e602d27ec876) (Article, towards data science): Lovely failure-first motivation. Read critically: its LayerNorm and multi-head treatments contain errors, corrected in Chapters 1 and 3 here.

**Landmark papers**

- **1943**, [A Logical Calculus of the Ideas Immanent in Nervous Activity](https://www.aemea.org/math/McCulloch_Pitts_1943.pdf), McCulloch and Pitts. Turned the neuron into a mathematical threshold unit and showed networks of them can implement logic and memory. *How to read it:* Read the assumptions and first theorems. The notation is dated; the idea is foundational.
- **1958**, [The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain](https://doi.org/10.1037/h0042519), Frank Rosenblatt. Made weights learnable from examples rather than set by hand, and connected learning to statistical generalization. *How to read it:* Read the opening questions and architecture. Skip the densest probability calculations on a first pass.
- **1986**, [Learning Representations by Back-propagating Errors](https://doi.org/10.1038/323533a0), Rumelhart, Hinton and Williams. Showed hidden units can discover useful internal representations when error gradients flow backward through the network. *How to read it:* Read all four pages. This is the shortest monumental paper on the shelf.
- **1998**, [Gradient-Based Learning Applied to Document Recognition](https://kamikoliu.github.io/article/Caffe-LeNet/LeNet.pdf), LeCun, Bottou, Bengio and Haffner. LeNet and the argument that learned features plus end-to-end gradient training beat hand-designed recognition pipelines. *How to read it:* Read the introduction, LeNet-5 section and comparisons. The systems sections are historical detail.
- **2012**, [ImageNet Classification with Deep Convolutional Neural Networks](http://www.cs.toronto.edu/~fritz/absps/imagenet.pdf), Krizhevsky, Sutskever and Hinton. AlexNet: ReLU, dropout, data augmentation and GPUs made deep networks decisively win at large-scale perception. *How to read it:* Read the architecture and results. Notice how many modern defaults appear at once.
- **2013**, [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781), Mikolov et al.. Word2vec showed meaning can live in learned vector geometry, the direct ancestor of token embeddings. *How to read it:* Read the model definitions and analogy examples.
- **2015**, [Batch Normalization: Accelerating Deep Network Training](https://arxiv.org/abs/1502.03167), Ioffe and Szegedy. Made deep optimization far more forgiving by controlling activation scale inside the network. *How to read it:* Read the method and learning-rate experiments; treat the original explanation critically.
- **2015**, [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385), He et al.. Residual connections let very deep networks learn corrections to an identity path. The Transformer residual stream inherits this idea. *How to read it:* Read the degradation problem, residual formulation and depth experiments.

### Chapter 2: Embeddings

**Keep exploring**

- [The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/) (Blog, Jay Alammar): Skip-gram, CBOW and negative sampling with clear diagrams.
- [Embedding Projector](https://projector.tensorflow.org/) (Interactive, TensorFlow): Explore high-dimensional embeddings with PCA, t-SNE and UMAP.
- [Vector Semantics and Embeddings](https://web.stanford.edu/~jurafsky/slp3/6.pdf) (Textbook, Jurafsky and Martin): Word vectors, similarity and evaluation.
- [Word Embeddings](https://lena-voita.github.io/nlp_course/word_embeddings.html) (Course, Lena Voita): From one-hot vectors to contextual embeddings.

**Landmark papers**

- **2003**, [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf), Bengio et al.. Learned embeddings inside a neural language model.
- **2013**, [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781), Mikolov et al.. word2vec.
- **2013**, [Distributed Representations of Words and Phrases and their Compositionality](https://arxiv.org/abs/1310.4546), Mikolov et al.. Negative sampling at scale.
- **2014**, [GloVe: Global Vectors for Word Representation](https://aclanthology.org/D14-1162/), Pennington, Socher and Manning. Global co-occurrence geometry.
- **2016**, [Enriching Word Vectors with Subword Information](https://arxiv.org/abs/1607.04606), Bojanowski et al.. FastText.
- **2018**, [Deep Contextualized Word Representations](https://arxiv.org/abs/1802.05365), Peters et al.. ELMo.
- **2018**, [BERT: Pre-training of Deep Bidirectional Transformers](https://arxiv.org/abs/1810.04805), Devlin et al.. Contextual Transformer representations.

### Chapter 3: The Transformer

**Keep exploring**

- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) (Blog, Jay Alammar): The canonical diagram-first walk through the original encoder-decoder model.
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) (Interactive, Georgia Tech Polo Club): A real GPT-2 running in your browser, with attention and sampling exposed.
- [LLM Visualization](https://bbycroft.net/llm) (Interactive, Brendan Bycroft): A 3D walk through a tiny GPT, down to individual matrix operations.
- [Attention, Step by Step](https://www.3blue1brown.com/lessons/attention/) (Video, 3Blue1Brown): Queries, keys and values as geometry. Pair it with the companion GPT lesson.
- [The Annotated Transformer](http://nlp.seas.harvard.edu/annotated-transformer/) (Code, Harvard NLP): The 2017 paper beside a working PyTorch implementation, dimensions included.
- [Lecture 8: Self-Attention and Transformers](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1254/slides_w25/cs224n-2025-lecture08-transformers.pdf) (Slides, Stanford CS224N): A rigorous lecture build-up from recurrence limits to self-attention and variants.
- [A Visual Guide to Attention Variants](https://magazine.sebastianraschka.com/p/visual-attention-variants) (Blog, Sebastian Raschka): What changed after 2017: grouped-query, multi-head latent and hybrid attention.
- [Let's Build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY) (Video + code, Andrej Karpathy): Build a decoder-only Transformer from a bigram baseline to multi-head attention.
- [LLM Architecture Gallery](https://sebastianraschka.com/llm-architecture-gallery/) (Gallery, Sebastian Raschka): 149 open-weight architectures drawn on the same axes, with fact sheets, layer mixes and KV-cache cost per token.
- [Understanding Positional Embeddings in Modern LLMs](https://magazine.sebastianraschka.com/p/understanding-positional-embeddings) (Blog, Sebastian Raschka): Learned, sinusoidal, RoPE and NoPE methods with worked numbers, code and current model choices.
- [Understanding and Coding the KV Cache in LLMs from Scratch](https://magazine.sebastianraschka.com/p/coding-the-kv-cache-in-llms) (Blog + code, Sebastian Raschka): Implement the cache and measure which tensors grow with context.
- [The Hundred-Page Language Models Book](https://www.thelmbook.com/) (Book, Andriy Burkov): Compact modern-decoder specifics. Credit only; examples here are original.
- [Understanding LLMs from Scratch Using Middle School Math](https://v2.towardsdatascience.com/understanding-llms-from-scratch-using-middle-school-math-e602d27ec876) (Article): Attention motivated by fixed-position weights failing. Caveat: LayerNorm and multi-head errors; trust this chapter for those.
- [Build a Large Language Model (From Scratch), Manning edition](https://www.manning.com/books/build-a-large-language-model-from-scratch) (Book, Sebastian Raschka): Build the block in code, step by step.

**Landmark papers**

- **2015**, [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473), Bahdanau, Cho and Bengio. Introduced attention as a learned soft alignment, freeing translation from one fixed-size sentence vector. *How to read it:* Read the model section and alignment figures.
- **2017**, [Attention Is All You Need](https://arxiv.org/abs/1706.03762), Vaswani et al.. Removed recurrence and convolution, made attention the whole sequence mixer, and unlocked parallel training at scale. *How to read it:* Read Figure 1, Section 3 and the training setup. Keep the appendix diagram from this chapter beside it.
- **2018**, [BERT: Pre-training of Deep Bidirectional Transformers](https://arxiv.org/abs/1810.04805), Devlin et al.. Established the encoder-only, pretrain-then-fine-tune pattern for language understanding. *How to read it:* Read masked language modelling, input embeddings and the ablation studies.
- **2020**, [Language Models Are Few-Shot Learners](https://arxiv.org/abs/2005.14165), Brown et al.. GPT-3 showed scale plus in-context examples can turn next-token prediction into a general task interface. *How to read it:* Read the introduction, few-shot setup and scaling discussion. The benchmark catalogue can be skimmed.
- **2020**, [GLU Variants Improve Transformer](https://arxiv.org/abs/2002.05202), Noam Shazeer. A short paper behind SwiGLU and the gated MLPs used in Llama-style models. *How to read it:* Read the variants and perplexity table.
- **2021**, [RoFormer: Enhanced Transformer with Rotary Position Embedding](https://arxiv.org/abs/2104.09864), Su et al.. RoPE encodes relative position by rotating queries and keys, now a default in modern decoders. *How to read it:* Read the motivation and relative-position derivation.
- **2022**, [In-context Learning and Induction Heads](https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html), Olsson et al.. Identified a concrete two-head circuit behind copying and much of in-context learning. *How to read it:* Read the mechanism and phase-change evidence; this is interpretability at its clearest.
- **2023**, [GQA: Training Generalized Multi-Query Transformer Models](https://arxiv.org/abs/2305.13245), Ainslie et al.. Grouped-query attention shrinks the KV cache while preserving most of multi-head quality. *How to read it:* Read the quality-versus-speed trade-off and uptraining method.

### Chapter 4: Tokenization

**Keep exploring**

- [Let's Build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE) (Video, Andrej Karpathy): Two hours that explain BPE, regex pre-splitting, special tokens and the strange behaviours tokenizers cause.
- [minbpe](https://github.com/karpathy/minbpe) (Code, Andrej Karpathy): A minimal BPE implementation with exercises that lead to a GPT-4-style tokenizer.
- [Tiktokenizer](https://tiktokenizer.vercel.app/) (Interactive, dqbd): Paste text and see exactly how OpenAI tokenizers split it, token by token.
- [Tokenizers](https://huggingface.co/learn/llm-course/chapter6/1) (Course, Hugging Face LLM Course, Chapter 6): BPE, WordPiece and Unigram with runnable examples and the Tokenizers library.
- [Byte Pair Encoding from Scratch](https://sebastianraschka.com/blog/2025/bpe-from-scratch.html) (Blog, Sebastian Raschka): A compact implementation-first explanation of merges, encoding and decoding.
- [tiktoken](https://github.com/openai/tiktoken) (Code, OpenAI): The production tokenizer library behind GPT models. Read the encoding definitions and regexes.

**Landmark papers**

- **1948**, [A Mathematical Theory of Communication](http://jontallen.ece.illinois.edu/uploads/537.F18/Papers/OLD/Shannon48.pdf), Claude Shannon. Founded information theory: entropy, redundancy, compression and the bit. Tokenization is applied source coding. *How to read it:* Read the introduction and discrete noiseless systems. Do not try to finish it in one sitting.
- **1994**, [A New Algorithm for Data Compression](https://jacobfilipp.com/DrDobbs/articles/CUJ/1994/9402/gage/gage.htm), Philip Gage. Byte pair encoding began as a practical compressor: repeatedly replace the most frequent adjacent pair. *How to read it:* Read the theory section; the C listings are optional.
- **2016**, [Neural Machine Translation of Rare Words with Subword Units](https://arxiv.org/abs/1508.07909), Sennrich, Haddow and Birch. Brought BPE into NLP and made open-vocabulary subword translation practical. *How to read it:* Read the algorithm and vocabulary-size experiments.
- **2016**, [Google's Neural Machine Translation System](https://arxiv.org/abs/1609.08144), Wu et al.. A production system paper that popularized WordPiece-style subwords inside a complete translation stack. *How to read it:* Read the model architecture and wordpiece section; skim deployment detail.
- **2018**, [SentencePiece: A Simple and Language Independent Subword Tokenizer](https://arxiv.org/abs/1808.06226), Kudo and Richardson. Removed assumptions about spaces and language-specific pre-tokenization, enabling multilingual subword models. *How to read it:* Read the design choices and comparison with BPE.
- **2018**, [Subword Regularization and Unigram Language Modeling](https://arxiv.org/abs/1808.06266), Taku Kudo. The probabilistic alternative to greedy merges: keep several segmentations and learn their probabilities. *How to read it:* Read the unigram model and subword regularization experiments.
- **2021**, [ByT5: Towards a Token-Free Future](https://arxiv.org/abs/2105.13626), Xue et al.. The counterargument: model bytes directly and pay in sequence length instead of vocabulary bias. *How to read it:* Read the trade-off discussion and robustness results.
- **2023**, [Language Model Tokenizers Introduce Unfairness Between Languages](https://arxiv.org/abs/2305.15425), Petrov et al.. Measured how tokenizer design becomes unequal cost, context and quality across languages. *How to read it:* Read the metrics and language comparisons.

### Chapter 5: Training

**Keep exploring**

- [Let's Reproduce GPT-2 (124M)](https://www.youtube.com/watch?v=l8pRSuU81PU) (Video, Andrej Karpathy): A full training run in public: model, batches, mixed precision, hyperparameters, evaluation and results.
- [nanoGPT](https://github.com/karpathy/nanoGPT) (Code, Andrej Karpathy): The minimal training loop worth reading line by line.
- [Language Modeling from Scratch](http://cs336.stanford.edu/) (Course, Stanford CS336): Tokenization, architecture, systems, scaling laws, data and alignment, built from first principles.
- [The Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook) (Playbook, Hugging Face): An unusually honest account of ablations, data mixes, failures, restarts and infrastructure behind SmolLM3.
- [The Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) (Playbook, Hugging Face): Data, tensor, pipeline and sequence parallelism explained with practical training configurations.
- [Optimization Algorithms](https://d2l.ai/chapter_optimization/index.html) (Book, Dive into Deep Learning): SGD, momentum, Adam and learning-rate schedules with derivations and code.
- [Build a Large Language Model (From Scratch)](https://sebastianraschka.com/llms-from-scratch/) (Book + code, Sebastian Raschka): Chapter notebooks for tokenization, attention, GPT implementation, pretraining and finetuning.
- [Build a Large Language Model (From Scratch), Manning edition](https://www.manning.com/books/build-a-large-language-model-from-scratch) (Book, Sebastian Raschka): The publisher page for the same build-it-yourself path.
- [Large Language Models: A Deep Dive](https://link.springer.com/book/10.1007/978-3-031-65647-7) (Book, Kamath et al., Springer): Companion to Chapter 7 Post-training: SFT, LoRA, alignment and RAG in one lifecycle map. Model examples are dated.
- [AI Engineering](https://www.oreilly.com/library/view/ai-engineering/9781098166298/) (Book, Chip Huyen, O'Reilly; print ISBN 9781098166304): Companion to Chapters 8, 13, 14 and 15: evaluation first, then serving numbers and feedback loops. Frontier examples date to late 2024.

**Landmark papers**

- **2014**, [Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980), Kingma and Ba. Adaptive per-parameter steps made large-network training much less sensitive to a single global learning rate. *How to read it:* Read the algorithm, bias correction and convergence discussion.
- **2020**, [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361), Kaplan et al.. Showed loss follows smooth power laws in parameters, data and compute, making large runs partly predictable. *How to read it:* Read the headline laws and allocation conclusions, then compare them with Chinchilla.
- **2020**, [Language Models Are Few-Shot Learners](https://arxiv.org/abs/2005.14165), Brown et al.. GPT-3 made the training objective itself the interface: predict text well enough and tasks emerge from prompts. *How to read it:* Read scale, in-context learning and limitations.
- **2022**, [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556), Hoffmann et al.. Chinchilla corrected the model-versus-data split and gave the roughly 20 tokens per parameter rule. *How to read it:* Read the three approaches and IsoFLOP analysis.
- **2023**, [Scaling Data-Constrained Language Models](https://arxiv.org/abs/2305.16264), Muennighoff et al.. Quantified repeated epochs: extra passes help, then decay, which matters when fresh text runs out. *How to read it:* Read the repeated-data scaling curves and practical recommendations.
- **2022**, [PaLM: Scaling Language Modeling with Pathways](https://arxiv.org/abs/2204.02311), Chowdhery et al.. A systems and training report from the first 540B dense model era, including failures and discontinuous improvements. *How to read it:* Read training stability, scaling and few-shot sections.
- **2024**, [The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783), Grattafiori et al.. A modern open training report: data curation, scaling-law choices, parallelism, quality control and post-training. *How to read it:* Read pretraining and infrastructure first; use the rest as a reference.

### Chapter 6: Multimodal

**Keep exploring**

- [CLIP: Connecting Text and Images](https://openai.com/index/clip/) (Blog, OpenAI): Contrastive pretraining, zero-shot transfer, and honest failure cases.
- [Understanding Multimodal LLMs](https://magazine.sebastianraschka.com/p/understanding-multimodal-llms) (Blog, Sebastian Raschka): How vision encoders, projectors and language models are combined.
- [The Illustrated Stable Diffusion](https://jalammar.github.io/illustrated-stable-diffusion/) (Blog, Jay Alammar): Latent diffusion, text conditioning and guidance, diagram by diagram.
- [Whisper](https://github.com/openai/whisper) (Code, OpenAI): A production speech recognizer with a spectrogram front end.
- [LLaVA](https://github.com/haotian-liu/LLaVA) (Code, Haotian Liu et al.): The encoder plus projector plus LLM recipe.
- [Vision Language Models Explained](https://huggingface.co/blog/vision_language_pretraining) (Blog, Hugging Face): VLM architectures and pretraining objectives with diagrams.

**Landmark papers**

- **1998**, [Gradient-Based Learning Applied to Document Recognition](https://kamikoliu.github.io/article/Caffe-LeNet/LeNet.pdf), LeCun, Bottou, Bengio and Haffner. LeNet: convolution, pooling and end-to-end learning. *How to read it:* Read the LeNet-5 architecture.
- **2012**, [ImageNet Classification with Deep Convolutional Neural Networks](http://www.cs.toronto.edu/~fritz/absps/imagenet.pdf), Krizhevsky, Sutskever and Hinton. AlexNet proved deep CNNs plus GPUs plus data. *How to read it:* Read architecture, ReLU and dropout.
- **2015**, [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385), He et al.. Residual connections made very deep networks trainable. *How to read it:* Read the degradation problem and residual formulation.
- **2020**, [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239), Ho, Jain and Abbeel. Diffusion generation became practical. *How to read it:* Read the forward and reverse process intuition.
- **2020**, [An Image is Worth 16x16 Words](https://arxiv.org/abs/2010.11929), Dosovitskiy et al.. The Vision Transformer: patches as tokens. *How to read it:* Read patch embedding and data-scale results.
- **2021**, [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020), Radford et al.. CLIP aligned image and text geometry contrastively. *How to read it:* Read objective, zero-shot setup and limitations.
- **2022**, [Flamingo: a Visual Language Model for Few-Shot Learning](https://arxiv.org/abs/2204.14198), Alayrac et al.. Cross-attention grafted vision onto a frozen LLM. *How to read it:* Read the Perceiver Resampler and gated cross-attention.
- **2022**, [Robust Speech Recognition via Large-Scale Weak Supervision](https://arxiv.org/abs/2212.04356), Radford et al.. Whisper: weak supervision at scale for speech. *How to read it:* Read the multitask format and zero-shot evaluation.
- **2023**, [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485), Liu et al.. LLaVA and the open VLM recipe. *How to read it:* Read the two training stages.
- **2024**, [Chameleon: Mixed-Modal Early-Fusion Foundation Models](https://arxiv.org/abs/2405.09818), Chameleon Team. One token stream for text and images. *How to read it:* Read the tokenizer and training stability sections.

### Chapter 7: Post-training

**Keep exploring**

- [TRL: Transformer Reinforcement Learning](https://huggingface.co/docs/trl) (Docs + code, Hugging Face): SFT, DPO, GRPO and PPO trainers with runnable recipes.
- [Constitutional AI](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback) (Research, Anthropic): Principles, self-critique and AI feedback as an alignment pipeline.

**Landmark papers**

- **2022**, [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155), Ouyang et al.. InstructGPT: SFT, reward model, PPO. *How to read it:* Method section and alignment tax.
- **2022**, [Constitutional AI](https://arxiv.org/abs/2212.08073), Bai et al.. AI feedback from written principles.
- **2023**, [Direct Preference Optimization](https://arxiv.org/abs/2305.18290), Rafailov et al.. Preference learning as classification.
- **2023**, [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050), Lightman et al.. Process rewards for reasoning.
- **2024**, [DeepSeekMath](https://arxiv.org/abs/2402.03300), Shao et al.. GRPO group-relative advantages.
- **2025**, [DeepSeek-R1](https://arxiv.org/abs/2501.12948), DeepSeek. Large-scale RLVR reasoning.
- **2021**, [LoRA](https://arxiv.org/abs/2106.09685), Hu et al.. Low-rank adapters.
- **2023**, [QLoRA](https://arxiv.org/abs/2305.14314), Dettmers et al.. 4-bit base plus adapters.

### Chapter 9: Reasoning

**Keep exploring**

- [Learning to Reason with LLMs](https://openai.com/index/learning-to-reason-with-llms/) (Research post, OpenAI): o1, RL-trained reasoning and test-time compute scaling.
- [DeepSeek-R1 repository](https://github.com/deepseek-ai/DeepSeek-R1) (Code + weights, DeepSeek): open reasoning model and distilled variants.

**Landmark papers**

- **2022**, [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903), Wei et al.. Worked examples elicit stepwise reasoning.
- **2022**, [Self-Consistency](https://arxiv.org/abs/2203.11171), Wang et al.. Sample many traces, majority-vote.
- **2022**, [STaR](https://arxiv.org/abs/2203.14465), Zelikman et al.. Verified traces become training data.
- **2023**, [Tree of Thoughts](https://arxiv.org/abs/2305.10601), Yao et al.. Search over reasoning states.
- **2023**, [Language Models Don't Always Say What They Think](https://arxiv.org/abs/2305.04388), Turpin et al.. Trace faithfulness limits.
- **2024**, [Scaling LLM Test-Time Compute Optimally](https://arxiv.org/abs/2408.03314), Snell et al.. Difficulty-adaptive inference budgets.
- **2025**, [s1: Simple Test-Time Scaling](https://arxiv.org/abs/2501.19393), Muennighoff et al.. Budget forcing with wait tokens.


### Chapter 10: Agents

**Keep exploring**

- [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) (Guide, Anthropic): workflows versus agents and architecture patterns.
- [Model Context Protocol](https://modelcontextprotocol.io/) (Spec): tools, resources, prompts, security notes.
- [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) (Survey, Lilian Weng): planning, memory, tool use.

**Landmark papers**

- **2020**, [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401), Lewis et al.
- **2022**, [ReAct](https://arxiv.org/abs/2210.03629), Yao et al.
- **2023**, [Toolformer](https://arxiv.org/abs/2302.04761), Schick et al.; [Reflexion](https://arxiv.org/abs/2303.11366), Shinn et al.; [Generative Agents](https://arxiv.org/abs/2304.03442), Park et al.; [SWE-bench](https://arxiv.org/abs/2310.06770), Jimenez et al.
- **2024**, [SWE-agent](https://arxiv.org/abs/2405.15793), Yang et al.; [tau-bench](https://arxiv.org/abs/2406.12045), Yao et al.


### Chapter 11: State of LLMs (December 26, 2026 snapshot)

**Primary and independent sources**

- [OpenAI, Introducing GPT-6.1 Sol](https://openai.com/index/introducing-gpt-6-1-sol/): tier prices and vendor claims.
- [Anthropic, Claude Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6): vendor benchmark table and safeguards.
- [Google, Introducing Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/): context, price and routing claims.
- [Meta, Introducing Muse Spark](https://ai.meta.com/blog/introducing-muse-spark-msl/): multimodal reasoning and multi-agent positioning.
- [Mistral 5 Nano and Flash release notes](https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview): public specs, prices and license.
- [DeepSeek API changelog](https://api-docs.deepseek.com/updates/): V4.1 Flash-1214 update.
- [DeepSeek V4.1-Flash-1214 release note](https://api-docs.deepseek.com/news/news261214/): primary open-source availability.
- [Qwen Cloud Qwen4-35B-A3B overview](https://www.qwencloud.com/models/qwen4-35b-a3b): official hosted page; architecture figures remain model-card-mirror reporting in Chapter 11.
- [Meta Muse Glimmer 30B research page](https://ai.meta.com/research/publications/muse-glimmer-30b-an-on-device-agentic-model/): primary earlier Glimmer; 1.5 specifics secondary/Epoch.
- [Epoch AI, laptop open models](https://epoch.ai/data-insights/laptop-open-models-eci-gap): independent open-model lag analysis.
- [METR capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/): time-horizon method and uncertainty.


**[Glossary](glossary/)**: every load-bearing term defined once, linked from first uses, with the running animal-and-street example threaded through the guide.


### Chapter 12: Systems

- [FlashAttention](https://arxiv.org/abs/2205.14135): IO-aware exact attention.
- [ZeRO](https://arxiv.org/abs/1910.02054): sharding optimizer state, gradients and parameters.
- [Megatron-LM](https://arxiv.org/abs/1909.08053): tensor parallelism.
- [NVIDIA performance guide](https://docs.nvidia.com/deeplearning/performance/dl-performance-gpu-background/index.html): arithmetic intensity and occupancy.
- [PyTorch profiler](https://pytorch.org/docs/stable/profiler.html): timeline-first optimization.

### Chapter 13: Evaluation

- [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685): judge bias and agreement.
- [SWE-bench](https://arxiv.org/abs/2310.06770): executable agent grading.
- [Anthropic statistical approach to model evals](https://www.anthropic.com/research/statistical-approach-to-model-evals): intervals and design.
- [METR time horizons](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/): long-task success and uncertainty.

14. **[RAG](rag/)**: indexing, chunking, hybrid retrieval, reranking, citations, GraphRAG, evaluation, security and cost. *Find → Ground → Cite.*
15. **[Production](production/)**: routing, caching, guardrails, observability, feedback, A/B and canary release, drift, incidents, privacy, cost SLOs and retraining triggers. *Ship → Observe → Improve.*
16. **[Futures](futures/)**: RSI and singularity scenarios with evidence labels, world models, robotics and VLA, continual learning, science, governance, bottlenecks and signposts. *Imagine → Test → Prepare.*

Local models, fine-tuning, classifiers and agent memory are covered explicitly in Systems, Inference, State of LLMs, Post-training and Agents, with glossary and notebook builds.


### Chapter 14: RAG

- [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401): Lewis et al.
- [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906): Karpukhin et al.
- [HNSW](https://arxiv.org/abs/1603.09320): approximate nearest neighbor graph search.
- [HyDE](https://arxiv.org/abs/2212.10496): hypothetical document embeddings.
- [Lost in the Middle](https://arxiv.org/abs/2307.03172): evidence position in long context.
- [GraphRAG](https://arxiv.org/abs/2404.16130): local to global graph retrieval.
- [Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval): Anthropic engineering guide.

### Chapter 15: Production

- [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/): Google SRE.
- [Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml): Google.
- [Hidden Technical Debt in Machine Learning Systems](https://arxiv.org/abs/1503.05194): Sculley et al.
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/): security risks.
- [OpenTelemetry GenAI conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/): trace vocabulary.

### Chapter 16: Futures

- [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html): Rich Sutton.
- [Mastering Diverse Domains through World Models](https://arxiv.org/abs/2301.04104): DreamerV3.
- [RT-2 Vision-Language-Action Models](https://arxiv.org/abs/2307.15818): robotics transfer.
- [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): NIST governance.
