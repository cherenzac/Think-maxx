# Agent Intern Game

public Think Best tool build — 2026-12-26 14:37 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.
Updated 2026-12-26 14:41 America/Los_Angeles: worked-example section added before the footer; no logic changed.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file delegate-and-verify game (`index.html`, zero external assets).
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
