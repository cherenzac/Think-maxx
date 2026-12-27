# Trending Teardown

ThinkMax Think Best tool — 2026-12-26 14:42 America/Los_Angeles (PT).
Supersedes: nothing (first build, Think Best rank 22). Changed: initial version.

Status: published Dec 26, 2026.

## What it is

A single-file monthly trending-teardown template and demo (`index.html`, zero
external assets), in four steps:

1. **Date the snapshot.** A date field (demo default 2026-12-01) drives a
   prominent dated-snapshot warning and the next monthly check date (same day
   next month, clamped to that month's length).
2. **Pick entries.** Nine fictional repos with invented star gains and pattern
   tags; six are pre-selected. Tick or untick to cover only what you inspected.
3. **Extract patterns.** Each pattern counts once per selected entry; bars and
   a live line rank recurrence (ties alphabetical), labelled as hypothesis,
   not proof.
4. **Draft the outline.** A copyable teardown outline regenerates live:
   month and snapshot date, dated warning, next check, selected entries,
   patterns by recurrence with examples, takeaway, empty borrow/skip prompts,
   and "Patterns only: no code, text, or branding copied."

An add-entry form rehearses next month (slug-style name, one-line hook, 1–3
patterns from the fixed list; demo set capped at 12, in memory only). A worked
example walks a fictional newsletter writer through a December teardown.

## Honest limits

- Every repo, hook, and star number is fictional; the template is the product.
- Pattern counts show recurrence, not causation; trending lists carry
  survivorship bias, timing, and audience effects.
- Tags are judgement calls; a real teardown should say who tagged and when.
- A monthly snapshot misses short spikes and slow growers — the trade for a
  cadence a person can keep.
- Borrow patterns, not code, text, names, or branding.
- Selections and additions live only in the page visit; nothing is stored.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking.
- Keyboard and touch: native date/checkbox/select/textarea/buttons, 44px
  targets, visible focus, aria-live warning, pattern line, and outline.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- Dynamic text is rendered with `textContent`/`createElement` only; no
  personal information, no secrets, fictional data only.
- Logic self-test: pure functions extracted from the inline script and run
  under Node (date parsing, next-month clamping incl. leap February, pattern
  extraction counts, entry validation, outline contents, and the worked
  example's exact counts). See the build report for results.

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
