# Number Provenance — Think Best #36 (public Think Best tool)

- **Date:** 2026-12-26 15:28 PST (America/Los_Angeles)
- **Supersedes:** nothing — first local draft of this tool
- **What changed:** initial build, public Think Best toolly. No index edit, no GitHub writes, nothing published.
- **Files:** `index.html` (the whole tool, single file) and this `README.md`
- **Future share URL (not live):** https://cherenzac.github.io/Think-maxx/sandbox/think-best/number-provenance/

## What it does

Paste text and it:

1. Finds every number token: percents, currency with scale words ($4.2 million),
   comma/decimal numbers, fractions, multipliers (10x), ISO dates, times, and
   version-shaped identifiers. Citation markers like `[1]` are not counted as
   numbers. Capped at 500 numbers / 20,000 characters.
2. Classifies each number from cues in its own sentence:
   **sourced** (source cue: "according to", named survey/report/study, citation,
   URL — vague "studies say" does not count), **derived** (calculation cue:
   `=`, total, average, sum…), **date** (date/time/version shape), or
   **unsourced** (no cue).
3. Shows a **provenance score**: dates excluded;
   `100 × (sourced + 0.7 × derived) ÷ (sourced + derived + unsourced)`.
   No scoreable numbers shows "—", not 100.
4. Renders the full text **highlighted** (colour plus underline style per class,
   with a legend) in a screenshotable card, and lists every unsourced number
   with its sentence context under "Numbers needing a source".
5. Copies a plain-text summary carrying the false-positive warning.

Two built-in samples, both fictional: a hype text (5 numbers, all unsourced,
score 0/100) and a careful text (8 numbers: 3 sourced, 1 derived, 2 unsourced
calculation inputs, 2 dates; score 62/100 — shown work does not source its inputs).

## Honest limits

- **It does not verify any number.** "Sourced" means a cue is present, not that
  the source exists, says this, or is any good. Derived means a cue is nearby,
  not that the maths is right.
- **False positives expected:** section/version/page numbers, scores, "3 reasons",
  and visible counts flag as unsourced. **False negatives too:** sources in
  neighbouring sentences or footnotes elsewhere are missed; spelled-out numbers
  ("fifty") are not scanned.
- The score measures provenance shown in the text, never accuracy.

## Safety, privacy, accessibility

- Single file, zero external resources; strict CSP meta (`default-src 'none'`,
  inline script/style only, connect/img/font/media/object/frame `'none'`,
  `form-action 'none'`, `base-uri 'none'`), `referrer: no-referrer`, skip link,
  breadcrumb + "Back to the Think Best cupboard", share meta for the future URL.
- Highlighting built only with `textContent`/`createElement` text nodes and
  `<mark>` elements; no `innerHTML`, no network, no storage, no tracking.
  Clipboard only on Copy click, with fallback.
- Claim-checker warm-paper palette plus amber (derived) and blue-grey (date)
  marks; computed contrast ≥ 7.92:1 for checked pairs in light and dark (AA+),
  and classes also differ by underline style, not colour alone. Dark follows
  OS with manual toggle.
- Keyboard: native controls, visible focus, Ctrl/Cmd+Enter to scan, focus to
  results, `aria-live` summary. Touch targets ≥ 44–48px. Fluid to 320px
  (buttons full-width under 420px), `prefers-reduced-motion` respected.
- Samples fictional; no personal data or secrets.

## Tests run (2026-12-26)

- Extracted inline script: `node --check` pass; in-page self-tests 9/9 via
  Node harness (hype 5 unsourced/score 0, careful 8 numbers/score 62 with
  3 sourced + 1 derived + 2 unsourced + 2 dates, year-vs-percent, derived
  total, vague "studies say" rejected, citation counts as sourced, no-numbers
  null score, markup inert). Extra checks: version/ISO-date/time classified
  date, `$4.2 million` sourced with report cue.
- Scan for `innerHTML`, `fetch(`, XHR, storage, `eval(`, `document.write`,
  WebSocket, `@import`, `url(`, external script/img: no hits. Only URLs are
  canonical/og share meta; hrefs are `#main`, `../../`, `../`.
- HTML parsed cleanly; all `getElementById`/`for`/aria references resolve.
- Not done: live-browser visual render at 320px (fluid by construction).
