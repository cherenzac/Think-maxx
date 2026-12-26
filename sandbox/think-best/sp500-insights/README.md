# Index Concentration, Explained (sp500-insights)

public Think Best tool build — 2026-12-26 14:42 America/Los_Angeles (PT).
Supersedes: nothing (first build). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## Educational only — not financial advice

This tool teaches how to read stock-index concentration. It contains **no
real prices, no real index weights, and no real monthly changes**, and it
makes no recommendation. All companies are fictional archetypes and all
numbers are clearly labelled illustrative. Real figures belong in the index
provider's own dated factsheet, not in a static page that would go stale.

## What it is

A single-file page (`index.html`, zero external assets):

- The core idea: in a cap-weighted index, influence is weight, not headcount;
  three questions for any index chart (top-10 share, cap- vs equal-weighted,
  price vs total return).
- A fictional archetype table (10 invented archetypes, illustrative weights
  summing to 35%, plus a 490-company toy tail), share bars, an equal-weight
  comparison toggle, and an "effective holdings" figure for the toy model.
- A concentration explorer: sliders/typed inputs for top-10 share, company
  count, and two hypothetical group moves, with average weights, top/tail
  ratio, equal-weight benchmark, contribution arithmetic shown as an equation,
  reset, and copy-summary.
- A worked example (35% top-10, 500 companies, +10% / −2% hypothetical →
  +2.2% index move; the equal-weight version flips sign), a "how to read a
  real index chart" checklist, honest limits, and in-page self-tests.

## Honest limits

- Educational only; not financial advice and not a description of any real
  index's current composition.
- Toy model: tail treated as equal-sized; dividends, fees, taxes, float
  adjustment, rebalancing, and corporate actions ignored.
- Contribution arithmetic (weight × return) ignores intra-period drift.
- "Effective holdings" summarises concentration only; it says nothing about
  risk, correlation, or expected return.

## Checks

- Strict CSP meta tag, referrer `no-referrer`, no external requests, no
  storage, no tracking.
- Keyboard and touch: native sliders/inputs/buttons/checkbox, 44px targets,
  visible focus, aria-live status, labelled bars; 320px layout holds.
- Dark mode follows the OS, with a manual toggle.
- Dynamic text rendered with `textContent`; no personal information, no
  secrets, fictional data only.
- Self-tests: 13 pure-logic checks run on load in the page (weight sums,
  equal weight, concentration ratios, worked-example arithmetic, effective
  holdings) and were also run in Node against the extracted script:
  13/13 passed on 2026-12-26.
