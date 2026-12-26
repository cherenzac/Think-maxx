# Tiny Tools Index

public Think Best tool build — 2026-12-26 14:42 America/Los_Angeles (PT).
Supersedes: nothing (first build, Think Best rank 21). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file demo (`index.html`, zero external assets) of a curated tiny-tools
index capped at 25 entries. The shelf starts full with 25 fictional
shipped-style entries (five each in Evaluate, Write, Build, Plan, Play), each
with a one-line blurb, a fictional shipped month, and an upkeep label. Search
(every query word must match name, category, or blurb), category filter, and
three sort orders drive the card grid, with a cap meter and live counts.

A "Propose a swap" panel enforces the cap: while the shelf is full, a
candidate (name 3–40 chars, known category, blurb 12–110 chars, unique name)
needs a named retiree — one in, one out. Check and apply run in memory only;
reset or reload restores the original shelf. A "Why cap it at 25?" section
states the rationale (scannability, forced ranking, upkeep budget, normal
retirement), and a worked example walks a fictional curator through a swap.

## Honest limits

- All entries, dates, and upkeep labels are fictional; cards carry no links,
  because invented links would be worse than none.
- The cap enforces a count, not quality; "better than the retiree" stays a
  human judgement.
- Search is plain substring matching, with no synonyms or usefulness ranking.
- Swaps live only in the page visit; nothing is stored.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking.
- Keyboard and touch: native search/selects/textarea/buttons, 44px targets,
  visible focus, aria-live counts and status, labelled cap meter.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- Dynamic text is rendered with `textContent`/`createElement` only; no
  personal information, no secrets, fictional data only.
- Logic self-test: pure functions extracted from the inline script and run
  under Node (cap status, filtering/sorting, candidate validation including
  the full-shelf refusal, swap application and id uniqueness, and the worked
  example's exact messages). See the build report for results.
