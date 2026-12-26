# AI Evals Atlas

Staged draft · 26 Dec 2026 · Private/local only · Not published

## Status

- Built locally in public Think Best tool. No GitHub push, no publication, no public listing.
- Publication is blocked until a separate identity and review gate passes. This file does not authorise publishing.
- Supersedes: nothing. First staged version.

## What it is

A single-file, click-to-navigate explainer of how frontier models are evaluated
for capability and safety: eight method cards with a detail panel, capability
and safety sections, a synthesis hypothesis with falsification tests, and
three scenarios (capability jump, evaluator disagreement, deployment drift).

## Editorial rules applied

- No invented evaluation numbers, scores, or results.
- Methods described generically; claims are about method, not about any
  specific model's performance.
- Source entries are placeholders pointing only to well-known organisation
  pages (METR, Anthropic Research, OpenAI Safety). Before any publication,
  each placeholder must be replaced with a dated, checked citation: title,
  date, model version, and section.
- No personal data, no credentials, no tracking, no external assets.

## How to view

Open `index.html` in a browser directly from disk. No server, build step, or
network access is needed. The only outbound links are the three source
placeholder links, and nothing loads until a reader clicks one.

## Accessibility & design

- Editorial design: warm paper, serif headlines, thin rules, green/rust
  accents, dark mode via `prefers-color-scheme`.
- Keyboard accessible: cards are native buttons, visible focus, skip link.
- `prefers-reduced-motion` respected; layout usable at 320px width.
- Strict Content-Security-Policy meta tag; zero external assets.

## Limits

Methods change quickly and public reports cover a subset of internal testing.
This page is a map for asking questions, not a verdict on any model.

## Next gate (before anything public)

1. Identity gate passes on a verified clean commit (separate process).
2. Replace every source placeholder with a dated, checked citation.
3. Re-run the staging tests and a privacy scan.
4. Explicit human approval for that specific publication packet.

Changed 2026-12-26 14:42 PT: added a fictional worked-example section (scenario, step-by-step, expected output) before the footer. No logic, CSP, or data changes.
