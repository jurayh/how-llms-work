# Tools

## Shared tested model pattern

Interactive calculators and challenges use one pure model function per
surface. The function takes plain inputs, returns plain numbers, and drives
the diagram, the telemetry/readout strip and the challenge grade. No second
copy of the arithmetic lives in rendering code.

Pages are self-contained single HTML files, so the model lives inline
between markers:

    /* MODEL:attention-variant */ ... /* /MODEL:attention-variant */
    /* MODEL:inference-workload */ ... /* /MODEL:inference-workload */

`node tools/test-models.mjs` extracts the exact inline code from the pages
and runs assertions on it: known values, ordering across variants, finite
outputs, dominance cases, and batching tradeoffs. Add a model by marking it,
extracting it in the harness, and asserting at least one hand-computed value
plus one ordering or limit case.

## Dual-review checklist

Before a chapter or interactive ships, run two fresh reviews that do not
share context with the build:

1. **Fact reviewer.** Reads the model, formulas and copy. Lists the real
   facts first, checks assumptions are stated, hand-set numbers are
   labelled, and tries to break the math at slider extremes.
2. **Design reviewer.** Sees only screenshots at reader size, never code.
   Checks first-look clarity, label clipping, focus hierarchy (at most two
   emphasized labels per step), and whether the biggest story is visible
   without hunting.

Headless gate before either review: page loads with no runtime errors, no
readout shows NaN or a placeholder, callouts stay on canvas, every step
lands clear of sticky bars, and no challenge is already solved on arrival.
Any blocker means fix, rebuild, re-shoot, review again.

Inspired by the Visualize skill patterns (single tested model, telemetry,
step rail, variant plus challenge, dual review), implemented originally
for this guide. Visualize itself is desktop-first; this guide stays
phone-first and light.

## Quiz bank validation

`node tools/test-quiz.mjs` extracts the question bank between the QUIZ-BANK
markers in `quiz/index.html` and checks structure, per-chapter coverage,
answer-position balance, difficulty mix, no em dashes, and that every
explanation pointer anchor exists in the target chapter HTML.

## Clean guide design

Every page carries one final override layer between `atlas-design`
markers, injected by `python3 tools/atlas-design.py` (idempotent; run it
after adding a page). The design stays crisp, light and easy to read:
near-white `#FCFCFA` background, white surfaces, ink `#171B1A`, restrained
vermilion, teal, violet and amber accents, subtle hairlines and cards.
No paper texture, contour rings, coordinate grid, margin coordinates,
stamp tags or plate motifs. Dark mode is clean charcoal. Type: Fraunces
for large display headings only, Inter for body and section headings,
IBM Plex Mono for labels and numbers, with system fallbacks.

The style block stays in `head` so anchor jumps use final margins, and
alignment selectors carry body-prefixed specificity so they win over
page-local fix layers accumulated at body end. It also carries the
alignment system: one 880px wrap with 24px desktop / 16px phone gutters
and exactly one menu per page. `python3 tools/single-menu.py` (idempotent)
generates it: 27 destinations in reading order (Home, Chapters 0-16 with
Core, Data, Pretraining, Principles Atlas and Interpretability interludes in place, then
Glossary, Notebook, Quiz and Sheets companions), two rows of 13 on
desktop, three rows at tablet width, and a collapsed Menu disclosure on
phones. One-pager sheets keep one contextual sheetnav instead, hidden in
print. There is no second lifecycle strip. Scroll margins match the
sticky menu height at each breakpoint; table wrappers scroll without
widening the page, and bar labels, formulas and timeline text wrap.

Chapter companion links (one-pager, quiz, stage, lab, timescale, master
sheet) use one normalized two-row flex layout from
`python3 tools/chapter-header.py` (idempotent), styled by the design
layer. Do not reintroduce inline pill paragraphs with negative margins
or dot separators; pills and text links need real gaps on desktop and
phone.

## Deep links

Every heading (h1-h4) and every section/article/details block is directly
linkable. `python3 tools/deep-links.py` (idempotent; run after adding a
page or heading) adds missing stable slug ids without touching existing
ids, and injects one copy-link affordance plus hash-activation script per
page: hovering or focusing a heading reveals a `#` that copies the full
section URL, arriving on a hash opens ancestor `details`, activates the
containing tour panel and syncs its step buttons, and scrolls clear of
the sticky menu via the design layer's scroll margins.
`python3 tools/test-links.py` is the inventory gate: unique ids, an id on
every heading, every block linkable, and every internal anchor link
(markup, home search, timescale and quiz pointers) resolving to a real id.

## Tensor visual language

Use the shared classes from `tools/atlas-design.py` for matrix and tensor visuals: token row labels, bracket frames (`.tensor-frame`), dotted-underlined shapes (`.tensor-shape`), persistent object colors (X/residual and V teal, Q violet, K amber, W/scores/weights/logits coral, head/MLP output violet), highlighted rows or cells, hover/tap cell provenance, and frozen versus dynamic badges (`.tensor-badge.frozen` / `.dynamic`). Keep the same language in the tiny worked example, attention row lab and shape flow.
