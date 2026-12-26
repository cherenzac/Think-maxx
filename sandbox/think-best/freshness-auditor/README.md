# Freshness Auditor

public Think Best tool build — 2026-12-26 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file tool (`index.html`, zero external assets) that ages an inventory
of pages/docs against a reference date (default 2026-12-26). Paste simple CSV
lines — `name, last-verified (YYYY-MM-DD), cadence-days, owner (optional)` —
or load the fictional sample inventory. Each item gets an age, next-due date,
and a status band as a share of its cadence: fresh under 75% elapsed, due
75–100%, stale past due to 150%, overdue beyond 150% (future-dated items count
as fresh and are flagged). Results sort by urgency, next due, name, or age,
with summary counts, ranked next actions, per-line parse errors, and a
copyable Markdown table plus actions. Invalid lines are reported, not fatal.

## Honest limits

- Dates and cadences are user-entered. Nothing is fetched, and no page is
  actually verified; "fresh" only means inside its review cadence.
- Content can be wrong right after verification, and stale content can still
  be accurate. Cadence choice and the 75%/150% bands are conventions.
- Simple CSV only: no quoted fields, so names/owners cannot contain commas.
- Ages are whole days between calendar dates, ignoring time and time zones.
- The sample inventory is fictional.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking, no upload.
- User input renders via `textContent`; Markdown output escapes pipes.
- Keyboard and touch: native controls, 44px targets, visible focus,
  aria-live status, labelled inputs, table with scoped headers.
- Dark mode follows the OS, with a manual toggle; 320px layout holds
  (table scrolls horizontally inside its card).
- Pure logic exposed for Node tests; extracted JS passes `node --check`.
- No personal information, no secrets, fictional samples only.
