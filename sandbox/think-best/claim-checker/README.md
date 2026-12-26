# Claim Checker — Think Best (public Think Best tool)

- **Date:** 2026-12-26 13:44 PST (America/Los_Angeles)
- **Supersedes:** nothing — first local draft of this tool
- **What changed:** initial build, public Think Best toolly. No GitHub writes, nothing published.
- **Files:** `index.html` (the whole tool, single file) and this `README.md`

## What it does

Paste text and it:

1. Splits the text into sentences (decimals like `3.5%` and abbreviations like `Dr.` do not split a sentence; input capped at 20,000 characters / 200 sentences).
2. Extracts claim-like sentences — those containing numbers, superlatives (best, fastest, only…), absolute wording (always, never, everyone, guaranteed…), "study says" phrasing (study, research, experts say, according to…), or dates/time references.
3. Flags each claim: **needs source**, **number unverified here**, **absolute wording**, **dated / may be stale** — or **source named, still verify it** when a source cue is present. Vague attribution ("according to experts", "studies say") does not count as a named source.
4. Builds an evidence checklist per claim (primary source, exact number/unit/sample/period, baseline, scope for absolutes, freshness for dates, one independent source). Checkboxes are tickable.
5. Shows an overall **receipt score** and a **Copy checklist** button that copies a plain-text summary including ticked items.

Two built-in samples, both fictional: a careful text (named fictional survey, sample size, dates, hedged conclusion) and a hype text (superlatives, guarantee, unnamed studies, stale date).

## Honest limits

- **It does not verify truth.** No web access, no fact-checking, no source lookup. It only pattern-matches the pasted text.
- The receipt score measures receipts *shown in the text*, never whether a claim is true. A named source can be wrong, weak, or misquoted.
- Claims with none of the matched patterns are missed. Sarcasm, context, and implication are invisible to it. A clean run is not proof of truth; a flag is not proof of falsehood.
- Month names only count as dates when capitalised with a day/year or after in/from/to/etc., so the modal verb "may" is not flagged — at the cost of missing some bare month references.
- Staleness uses the current year at runtime (a year older than last year counts as stale), so scores for dated text drift down over time by design.

## Receipt score

Per claim, up to 100: 40 for a named/cited source in the sentence, 20 for avoiding absolute/superlative wording, 20 for having no number or a number with context (unit plus baseline, sample, or time period), 20 for not leaning on a stale date. Overall score is the average across claim-like sentences; no claim-like sentences shows "—", not 100.

Sample results (scored with current year 2026): careful sample 80/100 (claims 100, 60; the hedged closing sentence is not claim-like), hype sample 20/100 (claims 20, 40, 0).

## Safety and privacy

- Single file, zero external resources: no scripts, styles, fonts, images, or network calls from anywhere else.
- Strict CSP meta: `default-src 'none'` with only inline script/style allowed; `connect-src 'none'`, `form-action 'none'`, `base-uri 'none'`, and img/font/media/object/frame all `'none'`.
- Pasted text is rendered only via `textContent` / `createElement` — never `innerHTML` — so markup in pasted text displays as inert text.
- No storage, no tracking, no accounts. Clipboard is written only when the user clicks Copy checklist (with a manual-copy fallback message if the browser refuses).
- Samples are fictional; the file contains no personal data or secrets.

## Accessibility and layout

- Editorial warm-paper style: Georgia serif, rust and green accents; dark mode follows the system preference with a manual toggle.
- All text/background pairs computed at WCAG AA or better (light theme minimum 7.92:1, dark theme minimum 8.59:1 for the pairs checked).
- Keyboard: native buttons/checkboxes, visible focus ring, Ctrl/Cmd+Enter to check, focus moves to results on check, `aria-live` summary.
- Touch: buttons at least 48px tall, checklist rows at least 44px.
- 320px: fluid layout, buttons go full-width under 420px, long words wrap; `prefers-reduced-motion` respected.

## How to use

Open `index.html` in any modern browser (double-click / `file://` works; no server needed). Load a sample or paste text, press **Check claims**, tick the evidence checklist as you verify each item against primary sources, then **Copy checklist** to take the list elsewhere.

## Tests run (2026-12-26)

- Node logic tests extracting the inline script: careful sample (3 sentences, 2 claims, score 80), hype sample (3 sentences, 3 claims, score 20, all flagged needs-source, stale-date and absolute flags present), empty text (score null), plain opinion (no claims), decimal/abbreviation sentence splitting, vague vs named attribution, markup payload preserved as inert text and included safely in copied checklist, future date not stale, modal "may" not a date, "in March" / "May 2026" are dates, "doubled" is a number claim, newline-separated lines. All passed. Two bugs were found and fixed during testing: modal "may" matching the month, and "doubled" missing from number patterns.
- Grep for external/unsafe patterns (`src=`, `href=`, `http(s)://`, `url(`, `@import`, `fetch(`, `XMLHttpRequest`, `innerHTML`, `eval(`, `localStorage`, `document.write`, `WebSocket`): no hits.
- HTML parsed cleanly with Python `html.parser`; CSP meta present as above.
- Contrast ratios computed for 14 foreground/background pairs across both themes: all ≥ 7.92:1 (AA pass).
- Not done: live-browser visual render at 320px (layout is fluid by construction; a visual check is still worthwhile before any wider use).
