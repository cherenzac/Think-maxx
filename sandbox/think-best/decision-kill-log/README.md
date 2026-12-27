# Decision Kill Log

ThinkMax Think Best tool — 2026-12-26 America/Los_Angeles (PT).
Supersedes: nothing (first build). Changed: initial version (Think Best tool 25).

Status: published Dec 26, 2026.

## What it is

A single-file log (`index.html`, shared site font stylesheet only, no other external assets) for decide / kill / park
calls. Each entry carries a verdict, the reasoning, criteria (one per line,
tickable as met), an optional owner role and reversal trigger, and a review
date — required for decide and park, optional for kill (no date = closed).
A reference date flags due/overdue reviews; filters isolate verdicts or due
reviews; stats count each verdict. Markdown export (copy button) is the only
persistence: the page stores nothing. Three fictional sample entries are the
worked example (1 decide scheduled, 1 kill closed, 1 park overdue at
2026-12-26). In-page self-tests cover validation, review states, summary
counts, and Markdown output.

## Honest limits

- A log records a call; it does not make the call right.
- Nothing is saved; refresh loses entries unless the Markdown was copied.
- Review dates only flag against the chosen reference date; no reminders.
- Ticking a criterion is an assertion, not evidence.
- Samples are fictional.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking.
- Keyboard and touch: native inputs/selects/checkboxes/buttons, 44px targets,
  visible focus, skip link, aria-live status, labelled controls.
- Dark mode follows the OS, with a manual toggle; 320px layout holds
  (single-column grid under 560px).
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
