# Tone Lock (Tool 34)

ThinkMax Think Best tool — 2026-12-26 15:27 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version, including a
worked fictional example and in-page self-tests.

Status: published Dec 26, 2026.

## What it is

A single-file tool (`index.html`, shared site font stylesheet only, no other external assets). Paste a writing
sample (up to 20,000 characters) and set four target tone sliders — Direct,
Warm, Formal, Playful (defaults 70 / 70 / 30 / 50). It reports crude
surface metrics (words, sentences, average sentence length, hedge words per
100 words, exclamation marks per 100 words, passive-ish sentences), a
0–100 fingerprint per dimension plotted against the target, a drift score
(average absolute gap across the four sliders), rewrite hints keyed to the
largest gaps, and a copyable plain-text report. Moving a slider re-scores
drift live. Samples under 40 words are flagged as mostly noise.

Worked example (both fictional, default target; numbers computed live in
the page so they cannot drift from the code):

- Stiff committee sample (58 words, average sentence 14.5 words, 4 of 4
  sentences passive-ish): fingerprint Direct 57, Warm 22, Formal 94,
  Playful 12; drift 41.
- Warm sample (45 words, average sentence 7.5 words, 2 exclamation marks):
  fingerprint Direct 75, Warm 91, Formal 8, Playful 87; drift 21.

## Honest limits

- Tone is subjective and the metrics are crude, stated up top, in the
  report, and in a "how it works" disclosure with the weighting logic in
  plain words. A low drift score means surface signals match the sliders,
  not that a reader will feel the intended tone.
- English-only word lists (hedges, warm words, playful words). Irony,
  dialect, and deliberate style breaks will be misread. Passive-ish
  detection is a regex (form of "be" + -ed/-en word), not grammar.
- Hedge words are sometimes the honest choice; the hints say so.
- Nothing is stored; closing the tab loses the sample. All example data is
  fictional; no personal information, no secrets.

## Checks

- In-page self-tests (button in Honest limits): 13 assertions over the pure
  logic — empty input, stiff-vs-warm ordering on Formal/Warm/Playful and
  sentence length, exclamation and passive-ish counts, drift ordering and
  zero-drift identity, 0–100 bounds, short-sample flag, hedge counting,
  report warning. All pass in a Node harness (2026-12-26). Fingerprint
  weights were retuned during testing so the warm sample no longer
  saturates at 100.
- `node --check` on the extracted script: pass. HTML parsed cleanly.
- Strict CSP meta (`default-src 'none'`, inline script/style only, connect/
  img/font/media/object/frame `'none'`), referrer `no-referrer`, skip link,
  breadcrumb + Back to the Think Best cupboard, canonical/OG/Twitter meta
  for the future sandbox URL. No external requests, storage, or tracking;
  the only URLs in the file are the canonical/OG ones.
- User text rendered with `textContent` only; no `innerHTML`, `eval`,
  fetch, or storage APIs (grep-verified). PII/secret scan of the folder:
  no hits.
- Keyboard and touch: native textarea/range/buttons, 48px targets, visible
  focus, Ctrl/Cmd+Enter to measure, aria-live summary, labelled bars with
  target ticks, copy feedback.
- AA light and dark (palette shared with Evidence Table; computed contrast
  minimum 6.22:1 across 14 foreground/background pairs), dark follows OS
  with manual toggle, single-column at 320px, reduced-motion respected.
- Not done: live-browser visual render at 320px (fluid by construction; a
  visual check is still worthwhile before any wider use).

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
