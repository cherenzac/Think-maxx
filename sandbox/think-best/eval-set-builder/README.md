# Eval set builder

ThinkMax Think Best · Dec 27, 2026

## Status

- Published Dec 27, 2026.
- Supersedes: nothing. First staged version.
- Category: Trust & Safety · Tool

## What it is

From a task spec and a category list, builds a balanced eval case table
across happy path, edge, adversarial, and refusal types: equal counts
per type in every category, a coverage matrix with uncovered types
named, and copy-ready markdown and CSV export. Spec keywords are woven
into case wording so scaffolds start closer to the real task.

## Hard rules

- Generated cases are scaffolds to edit, not a finished eval. Balanced
  counts are not coverage; the page says so.
- Deterministic templates only; no model call, nothing sent or stored.
  User input is rendered with `textContent` only, and markdown/CSV
  export escapes pipes, commas, and quotes.
- Bounds: spec 4,000 characters, at most 8 categories, at most 5 cases
  per cell (160 cases maximum).
- The sample ticket summarizer is fictional.

## Self-tests

Inline `runSelfTests()` in the page logic, verified under Node by
extracting the LOGIC block: 10 checks covering case counts, balance,
matrix cells, determinism, type subsets, category and per-cell caps,
CSV and markdown escaping, sequential IDs, and the empty case.

## How to view

Open `index.html` in a browser directly from disk. No server, build step,
or network access is needed. The shared `../../assets/fonts.css` link is
expected once integrated into the Think Best tree.
