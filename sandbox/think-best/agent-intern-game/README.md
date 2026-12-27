# Agent Intern Game

ThinkMax Think Best tool — 2026-12-26 14:37 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.
Updated 2026-12-26 14:41 America/Los_Angeles: worked-example section added before the footer; no logic changed.

Status: published Dec 26, 2026.

## What it is

A single-file delegate-and-verify game (`index.html`, shared site font stylesheet only, no other external assets).
Eight fictional tasks — meeting summary, invoice total, customer apology,
research claim, code fix, travel itinerary, data cleanup, brainstorm list.
For each, the player picks a delegation level (do it myself / draft only /
draft + check / auto with approval), then flags the flawed statements in
the simulated intern's output before choosing to approve the corrected
version or send it back. Scoring covers trust calibration: delegation
matched to stakes (10 pts/task) plus error spotting with false-alarm costs
(10 pts/task), a per-task lesson, a final grade, and a copyable summary.

## Honest limits

- Simulated and fictional: tasks, people, numbers, and planted flaws were
  invented for practice; no real agent runs and nothing leaves the page.
- Real agent errors are subtler than planted ones; spotting flaws in a
  short list is easier than in a long document under time pressure.
- Each task's "ideal" delegation level is a teaching judgement, not a rule;
  real calls depend on stakes, reversibility, and verification cost.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking, no upload.
- Keyboard and touch: every choice is a native button, 44px targets,
  visible focus, aria-live status and score, aria-pressed claim flags.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- DOM built with `textContent` only; no markup injection surface.
- No personal information, no secrets, fictional data only.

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
