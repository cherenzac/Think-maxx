# Accessibility Audit Kit

public Think Best tool build — 2026-12-26 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file tool (`index.html`, zero external assets) that runs static
heuristics over pasted HTML: missing `lang`, title, and viewport; images
without `alt`; heading order, skips, and multiple `h1`; vague or empty link
text; unlabeled buttons; form fields without an associated label; positive
`tabindex`; and `outline: none/0` focus removal. Findings carry approximate
line numbers, a capped-deduction heuristic score, and error/warning counts.
A foreground/background hex contrast calculator reports the ratio with AA/AAA
pass/fail for normal and large text. An 8-item manual checklist covers what
static checks cannot (keyboard flow, focus visibility, 44px target size,
screen reader, zoom, color-only signals, motion, error handling). Fictional
good and flawed samples are built in; the full report copies as plain text.

## Honest limits

- Static heuristics only. Not WCAG certification or a conformance claim.
- Cannot test screen-reader output, keyboard flow, rendered target size,
  zoom/reflow, motion, or whether alt text is meaningful.
- Regex parsing can miss complex markup and script-rendered content; external
  CSS is not seen, so focus/contrast findings are partial.
- Contrast assumes solid hex colors; gradients/images/transparency differ.
- The score is a triage aid, not a grade from any standard.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking, no upload.
- Pasted HTML is only read as text; findings render via `textContent`.
- Keyboard and touch: native controls, 44px targets, visible focus,
  aria-live status, labelled inputs.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- Pure logic exposed for Node tests; extracted JS passes `node --check`.
- No personal information, no secrets, fictional samples only.
