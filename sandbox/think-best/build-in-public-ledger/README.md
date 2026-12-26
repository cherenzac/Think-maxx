# Build-in-Public Ledger

public Think Best tool build — 2026-12-26 14:35 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file tool (`index.html`, zero external assets) for logging
build-in-public entries: date, type (ship / kill / park / fix / learn), title,
evidence note, and an optional next-check date. Fictional seed entries load
first. Filter by type, see counts per type, delete entries, export and copy a
markdown ledger, and optionally import pasted pipe-format lines
(`- 2026-01-05 | ship | Title | Evidence | next: 2026-01-12`); the export
round-trips through the importer, and unparseable lines are reported and
skipped. Entries live only in page memory.

## Honest limits

- Not persisted: no storage of any kind. Reload or close and entries are gone;
  copy the markdown to keep them.
- Self-reported: the tool records what is typed and cannot verify a ship, a
  kill, or any evidence. Evidence links are plain text, never fetched.
- Import understands only the pipe format above; other markdown is skipped.
- Counts show activity, not value, and can be gamed. Read the evidence.
- Seed entries are fictional teaching examples about an invented project.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking, no upload.
- User input rendered via `textContent` only; markdown export escapes pipes
  and collapses newlines.
- Keyboard and touch: native form controls and buttons, 44px targets,
  visible focus, aria-live status regions, labelled filter group.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- Extracted JS passes `node --check`; logic tests cover validation, counts,
  filtering/sorting, markdown export, and import parsing/skipping.
- No personal information, no secrets, fictional data only.

Worked example section added to `index.html` before the footer — 2026-12-26 14:41 America/Los_Angeles. Fictional, consistent with the in-page sample.
