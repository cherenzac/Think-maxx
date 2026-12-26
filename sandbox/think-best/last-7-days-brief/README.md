# Last 7 Days Brief

public Think Best tool build — 2026-12-26 America/Los_Angeles (PT).
Supersedes: nothing (first build). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file template builder (`index.html`, zero external assets). Paste
notes, one per line, each starting with a `YYYY-MM-DD` date and an optional
tag such as `[shipped]` or `#blocked`; choose the date the 7-day window ends
on. Notes inside the window are grouped into shipped / learned / blocked /
decisions / next by tag first, then keywords, with per-group counts plus
outside-window and undated counts. Claim-like lines (numbers, percentages,
strong outcome verbs) without a `[source: …]` marker are flagged
"evidence needed" in the grouped view and in the generated copyable brief.
Ships with a fictional sample week; clear and reload-sample buttons included.

## Honest limits

- Organizes pasted notes only; no external research, no claim verification.
- Dates are parsed simply: only a leading `YYYY-MM-DD` counts; other formats
  and impossible dates land in "undated".
- Keyword grouping can misfile lines that mention several groups; tags win
  over keywords, and unclassified lines default to Next.
- An evidence flag only checks for a source marker; a marker does not prove
  the source supports the claim.
- The sample week is fictional. Nothing is saved between visits.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking.
- Keyboard and touch: native textarea/date input/buttons, 44px targets,
  visible focus, aria-live status.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- Dynamic text is rendered with `textContent`; no personal information,
  no secrets, fictional data only.

Worked example section added to `index.html` before the footer — 2026-12-26 14:41 America/Los_Angeles. Fictional, consistent with the in-page sample.
