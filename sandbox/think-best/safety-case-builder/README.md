# Safety Case Builder

public Think Best tool build — 2026-12-26 14:35 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file tool (`index.html`, zero external assets) that guides building a
safety case: top claim, context and scope, hazard rows (name, severity and
likelihood 1–5, control, evidence), residual risk, and open questions. It
computes a severity × likelihood risk score and band per hazard
(low 1–4, medium 5–9, high 10–16, critical 17–25), band counts, a 5×5 risk
matrix, and a 9-check completeness score. It generates a copyable safety-case
document sorted by risk, with missing pieces flagged as `[GAP: …]`. A
fictional library-chatbot sample loads first; it can be reloaded or cleared
to blank. Nothing is saved.

## Honest limits

- Template and heuristic only: not certification, not an audit, not legal
  advice. Needs domain review before anyone relies on the output.
- Completeness scores form-filling, not truth or safety.
- Severity × likelihood is a rough sorting aid, not measured risk; a
  severity-5/likelihood-1 hazard can matter more than its score suggests.
- Evidence is self-reported text; nothing is fetched, tested, or verified.
- Unlisted hazards are invisible to the summary.
- The sample is fictional. Reload or close and work is gone; copy to keep it.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking, no upload.
- User input rendered via `textContent` / input `value` only.
- Keyboard and touch: native inputs, selects, and buttons, 44px targets,
  visible focus, aria-live status regions, labelled matrix cells.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- Extracted JS passes `node --check`; logic tests cover risk bands, matrix
  and band counts, completeness/gap detection, and document generation.
- No personal information, no secrets, fictional data only.

Worked example section added to `index.html` before the footer — 2026-12-26 14:41 America/Los_Angeles. Fictional, consistent with the in-page sample.
