# Evidence Table (Tool 30)

public Think Best tool build — 2026-12-26 14:41 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version, including a
worked example and in-page self-tests.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file tool (`index.html`, zero external assets) for listing claims
with their source, source date, and confidence (high / medium / low /
unknown). A review pass flags gaps per claim: missing claim, missing source,
missing or invalid date, future-dated source, stale source (older than a
user-set day limit relative to an "as of" date, default 365 days as of
2026-12-26), and low or unstated confidence. It shows clean/flagged/gap
totals, a per-claim gap table, and a copyable markdown export whose gaps
column travels with the table (pipes and newlines in cell text are escaped).
A loadable worked example (fictional harbour-town newsletter, four claims)
yields 2 of 4 claims clean and 4 gaps: one stale source, and one claim
flagged for missing source, missing date, and low confidence.

## Honest limits

- Checks that receipts exist and are plausible; it never fetches or reads a
  source, so it cannot tell whether the source supports the claim.
- Confidence is a self-assigned label; staleness is date arithmetic, and an
  old source for a stable fact may be fine.
- Nothing is stored; closing the tab loses the table unless the markdown is
  copied.
- All example data is fictional; no personal information, no secrets.

## Checks

- In-page self-tests (button in Honest limits): 11 assertions over the pure
  logic, including date validation and the worked-example totals.
- `node --check` on the extracted script and a Node harness running the same
  self-tests outside the page: pass (2026-12-26).
- Strict CSP meta tag, referrer no-referrer, skip link, no external requests,
  no storage, no tracking, no upload.
- Keyboard and touch: native inputs/select/buttons, 44px targets, visible
  focus, aria-live status and copy feedback, labelled table.
- Dark mode follows the OS, with a manual toggle; 320px layout holds
  (single-column grids, table scrolls inside its wrapper).
- Dynamic text rendered with `textContent` only; no markup injection surface.
