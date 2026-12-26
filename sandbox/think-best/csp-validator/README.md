# CSP / Zero-Asset Validator

public Think Best tool build, local only. Not published, not pushed anywhere.

- **Built:** 2026-12-26 13:44 PT (America/Los_Angeles)
- **Supersedes:** nothing — first version
- **What changed:** initial single-file tool plus this note
- **Files:** `index.html` (the whole tool), `README.md` (this note)

## What it is

One self-contained HTML file. Open `index.html` in any modern browser —
double-click it, or serve the folder locally. No build step, no install,
no network needed.

Paste HTML into the box and press **Analyze** (or Ctrl+Enter / Cmd+Enter
in the box). You get:

- A 0–100 score with a plain-language label. Deductions are capped per
  category so one repeated problem cannot bury the rest.
- Findings, worst first, each with a severity, a category, a line number
  (or "whole document"), an explanation, and the matching snippet shown
  as inert text.
- A suggested strict Content Security Policy, as a meta tag and as an
  HTTP response header, plus the external origins seen in the markup.
- A plain-text report you can copy.

Two fictional samples are built in: a clean zero-asset page and a leaky
page (external script/style/image/iframe, tracker, plain-HTTP link,
`target="_blank"` without `rel`, a form posting elsewhere, inline
handler, storage and network calls, `eval`). Sample domains are
example domains only. Loading a sample only fills the textarea; nothing
is fetched.

## What it checks

- CSP presence in markup and strength: `default-src`, `script-src`
  (`'unsafe-inline'`, `'unsafe-eval'`, wildcards, `http:`), `style-src`,
  `object-src`, `base-uri`, `form-action`, meta-tag limits.
- External scripts (and missing `integrity=` hashes), external
  stylesheets, `@import`, preconnect/dns-prefetch.
- External images and `srcset`, missing `alt`.
- Iframes (external origin, missing `sandbox`, missing `title`) and
  `object`/`embed`/`applet`.
- Inline event handlers, inline styles, `javascript:` URLs, `eval()` /
  `new Function()`, `innerHTML` assignment.
- Plain-HTTP references.
- `target="_blank"` without `rel="noopener noreferrer"`.
- Forms: posting to another origin, plain HTTP, missing action,
  GET near email/password fields.
- Storage and network calls: `localStorage`, `sessionStorage`,
  IndexedDB, `document.cookie`, `fetch()`, `XMLHttpRequest`,
  WebSocket, EventSource, `navigator.sendBeacon`.
- Known tracker signatures (Google Analytics/Tag Manager, DoubleClick,
  Meta Pixel, Mixpanel, Segment, Hotjar, Clarity, FullStory, Amplitude,
  Intercom, Plausible).
- `<base>` tags and meta refresh.

## Honest limits

- **Static text check only.** It never runs, renders, or fetches the
  pasted page. Runtime behavior, assets loaded after interaction, and
  anything a script builds later are invisible to it.
- A CSP sent as an HTTP response header does not appear in pasted HTML.
  "No CSP found" means none in the markup, not proof the live site has
  none.
- Words in comments, sample strings, or documentation can trigger
  findings. Pasting this validator's own source into itself will flag
  its detection patterns and sample text — that is expected.
- Line-based pattern matching can miss heavily obfuscated or
  dynamically assembled markup.
- The score is a triage aid, not a security audit. Passing it does not
  make a page safe.

## Privacy and safety of the tool itself

- Zero external assets: no fonts, scripts, styles, images, or frames
  loaded from anywhere. Everything is inline in the one file.
- Strict CSP meta tag on the page itself:
  `default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'`.
  Inline script/style are allowed only because a single file has
  nowhere else to put them; everything else is shut off.
- Pasted markup is handled as text end to end. Results are built with
  `createElement` and `textContent`; pasted input is never inserted as
  HTML, so it cannot run or render in the page.
- No network calls, no storage, no cookies. Closing the tab discards
  everything. Still, do not paste secrets or private data — structure
  alone is enough to analyze.

## Accessibility

- Semantic landmarks, labelled controls, visible focus outlines,
  status announcements via `aria-live`.
- Touch targets at least 48px tall; full keyboard operation.
- Light and dark mode via `prefers-color-scheme`; layout holds at
  320px wide; `prefers-reduced-motion` respected.
- Editorial warm-paper styling: Georgia serif, rust and green accents.

## Testing

- The page runs a logic self-test on load and reports the count in the
  footer (clean vs. leaky sample scores, category detection, empty
  input, suggestion shape, ordering, report).
- The analysis code is a pure function (`analyzeHtml`) with no DOM
  dependency, so it can also be exercised outside the browser by
  extracting the script block and requiring it in Node.
