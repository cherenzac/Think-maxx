# Tokenizer Playground

public Think Best tool build, 26 Dec 2026. Local only — not published, not pushed anywhere.

## What it is

A single-file page that shows how text might break into tokens, so the cost
of a prompt stops being abstract. Type or paste text and you get:

- An approximate token breakdown as labelled chips (common word, subword
  piece, number, punctuation/symbol, space/line break, emoji/Unicode).
  A leading space is shown attached to the following word (␣), dashed chips
  are continuation pieces, and ↵ / ⇥ mark line breaks and tabs.
- Token count, character count, characters per token, word count, and
  UTF-8 byte count.
- Estimated cost at two editable prices per 1M tokens, for one copy and
  for an editable number of copies/requests.
- A side-by-side comparison of the same request phrased three ways
  (verbose, plain, terse), all editable, with the cheapest outlined and
  the percentage saving against the longest version.
- Preset examples: plain English, verbose request, code, JSON, emoji,
  rare words, and IDs/numbers.
- A short explainer on why code, JSON, emoji, and rare words/names/IDs
  tend to cost more tokens than plain prose, each with a try-it button.

## Honest limits

This is a hand-written BPE-style heuristic, **not a real model tokenizer**.
It keeps a small list of common English words whole, splits other words
into familiar-looking 3–4 letter chunks, groups digits in threes, and
treats most punctuation, symbols, and emoji code points as separate
tokens. Real tokenizers learn their vocabulary from training data, so
exact splits and counts will differ by model — sometimes a lot for code,
non-English text, and names. Use it to build intuition and compare
phrasings, not to predict an invoice. For an exact count, use the
tokenizer for the model you will actually call.

Default prices ($2.50 and $0.50 per 1M tokens) are editable examples,
not a quote for any provider. The estimate covers input text only.

## Privacy and safety

- Client-side only: no network calls, no storage, no cookies, no
  analytics, no external assets (no fonts, scripts, images, or CDNs).
- Strict Content-Security-Policy meta tag:
  `default-src 'none'` with only inline script/style allowed and
  `connect-src 'none'`, `form-action 'none'`, `base-uri 'none'`.
- Pasted text is rendered with `textContent` only, never parsed as HTML,
  so markup in the input cannot execute or alter the page.
- Nothing is saved; refreshing the page clears everything.
- Breakdown rendering is capped at 2,000 chips so a huge paste stays
  responsive; counts and cost still cover the full text.

## Accessibility

- Keyboard accessible: labelled fields, real buttons, visible focus ring,
  logical tab order, screen-reader summary of the counts (debounced).
- Touch targets are at least 44px tall.
- Dark mode follows the system setting, with a manual toggle (kept in
  memory only, never stored).
- Layout works down to 320px wide; text/background pairs are chosen for
  WCAG AA contrast in both themes; reduced-motion is respected.

## How to run

Open `index.html` in any modern browser. No build step, no server,
no dependencies. It works offline and from a `file://` URL.

## Files

- `index.html` — the whole project: markup, styles, and script in one file.
- `README.md` — this file.

## Self-test

The tokenizer logic was exercised under Node by extracting the inline
script (the page wiring is skipped when there is no DOM). Checks:
token texts concatenate back to the exact input for every preset and for
edge cases (empty string, leading/trailing/multiple spaces, tabs and
newlines, emoji with ZWJ sequences, markup-like input); common words stay
whole while rare/long words split; numbers group in threes; stats and
cost formatting behave for empty input; and the HTML contains no
external URLs, no network/storage API calls, and no `innerHTML`.

Changed 2026-12-26 14:42 PT: added a fictional worked-example section (scenario, step-by-step, expected output) before the footer. No logic, CSP, or data changes.
