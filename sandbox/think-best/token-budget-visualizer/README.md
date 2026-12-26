# Token Budget Visualizer

public Think Best tool build — 2026-12-26 13:42 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file tool (`index.html`, zero external assets) that shows how a
context window budget is spent: system prompt, history, retrieved docs,
tools, and output reserve, as a stacked bar against the window size.
Sliders and typed inputs stay in sync; overflow is flagged with a limit
marker, a warning, and concrete trim tips aimed at the largest parts.
Cost is estimated from an editable price per 1M tokens, per request and
per 1,000 requests. Fictional presets: chat, RAG, agent loop, code review.
A plain-text summary can be copied.

## Honest limits

- Approximate arithmetic on entered numbers; it does not tokenize text.
- Real counts vary by model, tokenizer, language, and hidden scaffolding.
- One blended price; caching, batching, and split input/output rates differ.
- Unused output reserve may not be billed.
- Presets and the default price are fictional teaching examples.

## Checks

- Strict CSP meta tag, no external requests, no tracking, no upload.
- Keyboard and touch: native sliders/inputs/buttons, 44px targets,
  visible focus, aria-live status, labelled bar with a text legend.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- No personal information, no secrets, fictional data only.
