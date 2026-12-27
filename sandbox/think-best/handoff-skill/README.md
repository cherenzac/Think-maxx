# Handoff Skill

ThinkMax Think Best tool — 2026-12-26 14:41 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version, rank 27.

Status: published Dec 26, 2026.

## What it is

A single-file demo (`index.html`, shared site font stylesheet only, no other external assets) plus `SKILL.md`, the
workflow written as a reusable skill specification. The demo builds an agent
handoff packet from fields for task, sender/receiver roles, state (done, and
how verified), next steps in order, blockers, decisions already made, files
with checksums (`path | sha256:<hex>`), approvals needed / do-not-do, and open
questions. An 11-check completeness list runs live; missing pieces are flagged
`[GAP: …]` inside the copyable packet itself, malformed or missing checksums
are flagged per file, and a crude secret-like scan warns without quoting.
A fictional sample loads first; it can be reloaded or cleared. Includes a
worked-example section and an in-page logic self-test. Nothing is sent or
saved; copying and sending are separate human steps.

## Honest limits

- Completeness is shape, not truth: a complete packet can still describe the
  state wrongly. The receiver still verifies.
- A checksum proves a file matches what the sender hashed, not that the file
  is correct, safe, or the version anyone should want.
- The secret scan is a crude pattern match; it misses unusually phrased
  secrets and can flag harmless text. Read the packet before sending.
- Nothing is persisted: reload or close and the fields are gone.
- The sample and worked example are fictional, including the checksum.

## Checks

- Strict CSP meta tag, referrer `no-referrer`, skip link, no external
  requests, no storage, no tracking, no upload.
- User input rendered via `textContent` / textarea `value` only.
- Keyboard and touch: native inputs, textareas, and buttons, 44px targets,
  visible focus, aria-live status regions; dark mode follows the OS with a
  manual toggle; 320px layout holds.
- Extracted JS passes `node --check`; in-page self-tests cover packet
  sections, gap flagging, checksum validation, and the secret scan, and the
  same logic is exercised in a Node harness.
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
