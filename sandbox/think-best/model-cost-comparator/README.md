# Model cost comparator

ThinkMax Think Best tool — 2026-12-26 (America/Los_Angeles).
Supersedes: nothing (first build). Changed: initial version.
Tool 49 in the Think Best set. Type: Tool. Category: Work & Money.

Status: published Dec 26, 2026.

## What it is

A single-file tool (`index.html`, no external assets) that compares up to three models on prices the
user enters: per-1M-token input, cached-input (optional), and output
prices, plus monthly input/output volume in millions and a cache hit rate.
It computes monthly and yearly cost per model, bar chart, cheapest-vs-
priciest savings, and the break-even output-to-input ratio where the two
cheapest models swap places. A plain-text summary can be copied.

Dated honesty: there are deliberately NO built-in real prices. Model
prices decay, so a shipped price list becomes a wrong answer; the user
supplies current prices. The preloaded sample (Fictional Alpha/Beta/Gamma)
is labeled fictional in the page, the status line, and the copied summary.

## Honest limits

- Entered prices are only as current as the user makes them.
- Token volumes are user estimates; tokenizers differ by model.
- One cache hit rate for all models; cache write fees and minimums are
  not modeled. Batch/commit discounts, retries, and quality are not
  modeled.
- Volume alone never flips the ranking (linear cost); mix and cache rate
  do, which the break-even line states.

## Checks

- Exact CSP meta per Think Best standard; no network, storage, or
  external assets; `textContent` only, no `innerHTML`.
- Breadcrumb ThinkMax > Think Best > name, back-to-cupboard link,
  type + category shown, solid-color hero, sentence-case labels, no
  shadows, 14px radius, pill buttons only.
- Keyboard and touch: native inputs/buttons, 44px targets,
  focus-visible outlines, aria-live verdict and status, labelled bars.
- AA palette in light and dark (OS preference plus manual toggle),
  320px layout, reduced-motion respected.
- No personal name, email, or city anywhere. Fictional data only.
- Logic tested with node (cost math, cache handling, break-even ratio);
  see the build report for counts.
