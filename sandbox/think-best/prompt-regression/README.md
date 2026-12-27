# Prompt Regression (Tool 29)

ThinkMax Think Best tool — 2026-12-26 14:41 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version, including a
worked example and in-page self-tests.

Status: published Dec 26, 2026.

## What it is

A single-file tool (`index.html`, shared site font stylesheet only, no other external assets) for keeping prompt
test cases. Each case has a name, an input/scenario note, "must contain"
checks and "must not contain" checks (one phrase per line), and a field for
the pasted output from the current prompt. Running the checks produces a
pass/fail table listing every check, case and check totals, and a copyable
plain-text report. Cases with no output or no checks are reported as blocked,
never as passed. Case-insensitive matching is on by default and can be
switched off. A loadable worked example (fictional parcel-shop support
prompt, three cases, one deliberately failing on a forbidden "full refund"
promise) shows the regression-catching loop: 2 of 3 cases pass, 6 of 7
checks pass.

## Honest limits

- Substring checks only; presence of a phrase proves nothing about facts,
  reasoning, tone, or quality. Passing is a floor, not a grade.
- Checks are brittle to harmless rewording until the case is updated.
- No model is run; outputs are pasted by hand. Nothing is stored, so closing
  the tab loses the suite unless the report is copied.
- All example data is fictional; no personal information, no secrets.

## Checks

- In-page self-tests (button in Honest limits): 10 assertions over the pure
  logic, including the worked-example totals.
- `node --check` on the extracted script and a Node harness running the same
  self-tests outside the page: pass (2026-12-26).
- Strict CSP meta tag, referrer no-referrer, skip link, no external requests,
  no storage, no tracking, no upload.
- Keyboard and touch: native inputs/buttons/checkbox, 44px targets, visible
  focus, aria-live status and copy feedback, labelled table.
- Dark mode follows the OS, with a manual toggle; 320px layout holds
  (single-column grid, table scrolls inside its wrapper).
- Dynamic text rendered with `textContent` only; no markup injection surface.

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
