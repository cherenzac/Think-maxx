# Diff Narrator

ThinkMax Think Best tool — 2026-12-26 14:41 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version, rank 28.

Status: published Dec 26, 2026.

## What it is

A single-file tool (`index.html`, shared site font stylesheet only, no other external assets). Paste a unified diff
and it narrates it in plain language: files changed by kind (code, test, docs,
dependency, config, data), lines added/removed, hunks, and heuristic risk
flags ordered high to low — secret-like text added (described, never quoted),
auth/permission keywords, dependency/schema/config changes, deleted or binary
files, mode changes, code changed with no test file, very large or
deletion-heavy diffs, added TODO/FIXME, and debug output. Two fictional
samples (calm and risky) load on demand; the risky one loads first. Includes
a worked-example section, a copyable summary, and an in-page logic self-test.
No code is run; nothing is uploaded or stored.

## Honest limits

- Pattern matching, not understanding: it cannot tell whether a change is
  correct, intended, or complete. No flags does not mean safe.
- It sees only the pasted diff — no surrounding code, tests, or history.
- Renames, binaries, and mode changes appear only if the diff text says so;
  generated files can drown the counts.
- Secret detection is crude. A real secret that was ever committed must be
  treated as exposed and rotated; deleting the line is not enough.
- Nothing is persisted. Samples are fictional, including the placeholder
  secret-like line, which the summary deliberately never quotes.

## Checks

- Strict CSP meta tag, referrer `no-referrer`, skip link, no external
  requests, no storage, no tracking, no upload.
- Pasted text rendered via `textContent` / textarea `value` only; flagged
  secret-like lines are never echoed into the summary.
- Keyboard and touch: native textarea and buttons, 44px targets, visible
  focus, aria-live status; dark mode follows the OS with a manual toggle;
  320px layout holds.
- Extracted JS passes `node --check`; in-page self-tests cover parsing,
  counts, flag rules, file-kind classification, and secret non-quoting, and
  the same logic is exercised in a Node harness.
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
