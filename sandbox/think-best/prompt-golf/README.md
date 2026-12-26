# Prompt Golf

public Think Best tool build — 2026-12-26 America/Los_Angeles (PT).
Supersedes: nothing (first build). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file game (`index.html`, zero external assets) with 6 rounds. Each
round shows a bloated fictional prompt and a par character budget; the player
rewrites it shorter while keeping five required elements (goal, audience,
format, constraint, example), detected by keywords shown in a checklist.
Each element can be switched off to drop it from scoring. Score is 0–100:
up to 50 for brevity (full at or under par, scaled above it) plus up to 50
for coverage of switched-on elements. Includes per-round hints, character
and approximate-token counts, best score per round and total for the visit
(in memory only), reset, and copy-final-prompt.

## Honest limits

- Keyword coverage is crude: it cannot judge whether an element is expressed
  well, or even meant.
- Shorter is not always better; cutting context or examples can make a
  prompt worse while the score rises.
- No model is run, so answer quality is not measured.
- Token counts are a rough characters-divided-by-four estimate.
- Par values and all prompts are fictional, invented for the game.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking.
- Keyboard and touch: native textarea/checkboxes/buttons, 44px targets,
  visible focus, aria-live status, labelled score meter.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- Dynamic text is rendered with `textContent`; no personal information,
  no secrets, fictional data only.

Worked example section added to `index.html` before the footer — 2026-12-26 14:41 America/Los_Angeles. Fictional, consistent with the in-page sample.
