# Cost Guard

ThinkMax Think Best tool — 2026-12-26 America/Los_Angeles (PT).
Supersedes: nothing (first build). Changed: initial version (Think Best tool 26).

Status: published Dec 26, 2026.

## What it is

A single-file agent-run cost estimator (`index.html`, shared site font stylesheet only, no other external assets)
with budget guardrails. Inputs: runs, steps per run, input/output tokens per
step, tool calls per run, and retry/waste overhead. Prices are fictional and
editable, with three invented preset tiers (small $0.50/$1.50, mid $3/$15,
large $15/$75 per 1M in/out tokens) labeled fictional in the UI, the worked
example, and the Markdown export. Guardrails: budget cap with warn and stop
thresholds (percent of budget), a hard steps-per-run cap, and a hard
cost-per-run cap; the verdict is OK / WARN / STOP with reasons. Outputs:
cost per run, total, percent of budget, total tokens, max runs inside the
stop line, runs until the warn line, a 0.5×/1×/2×/5× scale table, and a
copyable Markdown summary. Worked example (the defaults): $0.2442/run,
$24.42 for 100 runs, 48.8% of a $50 budget, 204 max runs. In-page self-tests
cover the arithmetic, threshold trips, and input clamping.

## Honest limits

- All prices are fictional; real pricing, caching, and batching are not modeled.
- Token counts are user estimates; averages hide long-tail retry/loop runs.
- Embeddings, storage, human review, and wrong-answer costs are excluded.
- The page enforces nothing; thresholds must be wired into the real runner.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking.
- Keyboard and touch: native inputs/buttons, 44px targets, visible focus,
  skip link, aria-live verdict, labelled budget meter and table.
- Dark mode follows the OS, with a manual toggle; 320px layout holds
  (single-column grid under 560px, table scrolls in its wrapper).
- Dynamic text rendered with `textContent`; no personal information,
  no secrets, fictional data only.

## Audit B fixes — 2026-12-26 21:17 America/Los_Angeles
Supersedes: earlier check claims in this README where they conflict.
Changed: shared accessibility/print/export layer (system body font, 16px inputs,
no shadows/gradients in rendered hero/next cards, forced-colors and print styles,
reduced-motion hard stop, noscript note, download/print for readonly exports,
share button never copies a local file path, theme button state synced to OS
dark mode) plus tool-specific high-severity fixes from the slice-B audit
(shortcut modifier guards, secret-pattern coverage, CRLF diffs, real calendar
dates, finite cost caps, markdown-export escaping, unicode handling, input caps
and focus management where applicable). Published Dec 26, 2026.
Retest: all inline scripts pass `node --check`; exported/pure self-tests re-run.
