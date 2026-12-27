# Meeting claim log — Think Best (private local draft)

- **Date:** 2026-12-26 18:00 PST (America/Los_Angeles)
- **Supersedes:** nothing — first local draft of this tool (tool 41)
- **What changed:** initial build, staged privately. Files only; no GitHub writes, nothing published.
- **Files:** `index.html` (the whole tool, single file) and this `README.md`
- **Type / category:** Tool · Work & Money

## What it does

Log claims made in meetings, each with an owner, the date it was said, a
"source still needed" flag, and a verdict you set later: kept, broken, or
unknown. Verdicts and source flags can be changed inline as evidence arrives;
claims can be filtered (all / unknown / kept / broken / source needed) and
removed. **Copy summary** copies a plain-text log with the score.

The accountability score is kept ÷ (kept + broken), shown next to the decided
count (for example 3 / 4) and the number of claims still needing a source.
Unknown claims neither raise nor lower the score. With no decided claims the
score shows "—", not 100%.

A built-in fictional sample (four invented claims, fictional owners) scores
67%: 2 kept, 1 broken, 1 unknown with a source outstanding.

## Honest limits

- It records verdicts; it cannot check them. A "kept" mark is only as good as
  the evidence behind it.
- The score rewards deciding claims, so it must be read with the decided
  count. Leaving hard claims unknown forever keeps the score clean.
- It cannot tell a bold, falsifiable claim from a vague one. That discipline
  is the user's: a number, a date, a named owner.
- Nothing is stored. Reloading clears the log; copy the summary to keep it.

## Safety and privacy

- Single file. No external references at all; no scripts, images, fonts, or network calls.
- CSP meta: `default-src 'none'` with only inline script/style allowed;
  connect/media/object/frame/form-action/base-uri `'none'`, font `data:` for the shared site fonts.
- User input is rendered only via `textContent` / `createElement`, never as
  markup. No storage, no tracking, no accounts. Clipboard is written only on
  the Copy summary click, with a manual-copy fallback message.
- Sample data is fictional; the file contains no personal data.

## Accessibility and layout

- Solid-color hero, sentence-case labels, 14px radius, pill buttons only, no
  shadows. Serif headings/reading (Source Serif 4 stack), sans UI (Source
  Sans 3 stack).
- Light and dark themes via `prefers-color-scheme`, AA contrast pairs.
- Keyboard and touch: native controls, 44px minimum targets, visible
  focus, `aria-live` score and status summaries, breadcrumb and back link.
- Fluid layout for 320px widths; `prefers-reduced-motion` respected.
- Demo controls sit directly under the hero; worked fictional example and
  honest-limits sections follow. Next tools: Claim checker, Meeting to
  decisions.

## Tests run (2026-12-26)

- `node --check` on the extracted inline script: pass.
- Node logic tests (shared run with Abstract shrinker, 27 assertions total
  across both tools; this tool's share): sample counts and 67% score, empty
  log score null, blank claim rejected, invalid verdict/date sanitized,
  owner default, filters, summary text, markup kept as inert text,
  all-unknown log unscored. All passed after fixing worked-example word
  counts in the sibling tool.
- File size under 35KB; PII scan clean (see build report).
- Not done: live-browser visual render at 320px.
