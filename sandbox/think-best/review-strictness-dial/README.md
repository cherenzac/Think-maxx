# Review Strictness Dial (Tool 40)

public Think Best tool build — 2026-12-26 15:28 PST (America/Los_Angeles).
Supersedes: nothing (first build). Changed: initial version, including
worked fictional examples and in-page self-tests.

Status: PRIVATE. Not published. No index edit, no GitHub writes. Identity
gate and owner review must pass before anything here goes public.

## What it is

A single-file calibration game (`index.html`, zero external assets),
distinct from code-scorecard: there is no quality grade. Paste code or
writing (auto-detect, or force a mode), then turn one dial — gentle,
standard, strict, ruthless. Findings are cumulative: each turn admits
smaller patterns, and every finding already shown is re-ranked, from
"worth a look" (gentle) through "should fix" and "must fix" to "blocker"
(ruthless). The copyable review is framed in the tone of the chosen stop,
blunt about the work and never about the person.

The game: guess the ruthless finding count before revealing the ladder
(gentle/standard/strict/ruthless counts side by side). The verdict names
whether you braced for worse or waved things through. The lesson is the
reviewer's calibration, not the count.

Heuristics, by dial stop:

- **Code.** Gentle: `eval`/`new Function`, `innerHTML` assignment,
  hard-coded secret-looking values, empty `catch`. Standard adds loose
  equality, `console.*`, TODO/FIXME, hard-coded localhost, `await` with
  no `try` anywhere, lines over 120 chars, nesting 5+. Strict adds `var`,
  `any`, commented-out code, 5+-parameter functions, magic numbers 100+,
  lines over 100, nesting 4, lines repeated 3+ times. Ruthless adds
  single-letter names, magic numbers 10–99, lines over 80, nesting 3.
  One issue counts once, at the mildest stop its size earns.
- **Writing.** Gentle: absolute/superlative claims, numbers with no
  source cue in the sentence. Standard adds intensifiers, passive
  constructions, clichés, sentences over 35 words. Strict adds hedges,
  exclamation marks, repeated words, adverb clusters, 26–35-word
  sentences. Ruthless adds lone adverbs, weak openers, all-caps words,
  spacing slips, 19–25-word sentences.

Worked fictional examples: code sample ladder 4/7/10/12; writing sample
(harbour app) ladder 2/5/7/10. Both computed by the page and asserted in
the self-tests.

## Honest limits

- **Heuristic only.** Pattern matching on pasted text: no compiler, no
  tests, no reading for meaning. A deliberate `eval` in a sandbox and a
  security hole look identical here; so do an earned passive and a lazy
  one.
- Counts compare strictness settings against each other. They are not a
  quality score, and a clean gentle pass proves nothing.
- Ruthless is a game setting, not a review standard to inflict on anyone.
- Auto-detect can misread prose full of braces or code with no symbols;
  the mode radios override it.
- Input caps: 20,000 characters, 600 code lines, 200 sentences.
- All sample data is fictional (the "token" is an invented demo string);
  no personal information, no secrets.

## Safety, privacy, accessibility

- Strict CSP meta (`default-src 'none'`, inline script/style only,
  connect/img/font/media/object/frame/form-action/base-uri all `'none'`),
  referrer `no-referrer`, skip link, breadcrumb, share meta pointing at
  the future sandbox URL (not live; nothing published).
- No network, storage, tracking, or accounts. Clipboard written only on
  the Copy button, with a select-and-copy fallback.
- Pasted text rendered only via `textContent`/`createElement`.
- Warm-paper editorial style matching claim-checker/evidence-table; light
  and dark themes (system preference plus manual toggle) reusing their
  AA-checked palette. Keyboard: native radio dials (arrow keys work),
  visible focus, Ctrl/Cmd+Enter to review, `aria-live` summary and game
  verdict. Touch targets at least 48px. Fluid 320px layout; reduced
  motion respected.

## Tests run (2026-12-26)

- `node --check` on the extracted inline script: pass.
- Node harness running the in-page self-tests: 13 of 13 pass, including
  both worked-example ladders (4/7/10/12 and 2/5/7/10), monotonic ladder,
  auto-detect both ways, rank-framing endpoints, strict equality not
  flagged, long line counted once, guess verdicts, and empty input.
  One bug found and fixed during testing: intensifiers ending in -ly
  (basically, really) were double-counted as an adverb cluster.
- Pattern scan for external/unsafe constructs and an HTML parse check:
  see the build report for results.
- Not done: live-browser visual render at 320px (fluid by construction;
  worth a visual check before any wider use).
