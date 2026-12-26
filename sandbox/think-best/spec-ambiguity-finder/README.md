# Spec Ambiguity Finder — Think Best (Tool 38, public Think Best tool)

- **Date:** 2026-12-26 15:29 PST (America/Los_Angeles)
- **Supersedes:** nothing — first local draft of this tool
- **What changed:** initial build, public Think Best toolly. No index edit, no GitHub
  writes, nothing published.
- **Files:** `index.html` (the whole tool, single file) and this `README.md`
- **Planned public path (not live):**
  `https://cherenzac.github.io/Think-maxx/sandbox/think-best/spec-ambiguity-finder/`

Status: PRIVATE. Identity gate and owner review must pass before anything
here goes public.

## What it does

Paste a spec, ticket, or requirements list (headings, bullets, and
definitions like "Member means …" are recognised) and it:

1. Flags **ambiguous words** by category — time/speed (fast, soon, quickly,
   real-time…), quality (easy, intuitive, robust, secure, scalable…),
   quantity/size (many, large, significant, etc.…), scope/optionality
   (as needed, if necessary, ideally…), weak modals (should, may, might,
   could), absolutes (always, never, guaranteed…), and vague verbs
   (handle, support, enhance…) when the statement carries no number.
2. Flags **missing acceptance criteria**: no acceptance-criteria section, no
   measurable threshold anywhere (number with unit/limit/time bound), and
   each requirement (must/shall/will/should/need to, or imperative bullet)
   with no measurable criterion — measurable means at least two of: number,
   condition (when/if/given…), observable verb (shows, rejects, records…),
   named output (date, reason, status, ID…).
3. Flags **undefined actors** (user, admin, support, system, team, they…)
   used but never defined in the pasted text, plus actorless passives
   ("support will be notified" — by whom?). Actors defined with "X means …",
   an Actor:/Role: line, a glossary entry, or an inline parenthetical are
   not flagged.
4. Flags **untestable statements**: subjective quality with no measure,
   absolutes, improvement with no baseline, future work with no date or
   trigger, negative requirements with no threshold, and compound
   statements that should be split so each part can pass or fail alone.
5. Shows an **ambiguity score** (higher = vaguer) and a **copyable questions
   list** generated from the flags: what "fast" means, who each actor is,
   what observable result passes. Two built-in samples, both fictional:
   clear (score 0) and vague (score 89).

## Honest limits

- **Keyword heuristics only. No model, no understanding.** Synonyms outside
  the word lists, contradictions between sections, missing requirements, and
  wrong requirements are invisible.
- Definitions in other documents do not count: an actor defined in a linked
  glossary is flagged until the definition is in the pasted text.
- "Should" and "may" are flagged as weak modals even where a style guide
  defines them precisely. Confirm, then ignore.
- Numbers count as measurable even when they are the wrong numbers. A low
  score means few flagged words, never that the spec is clear, complete,
  feasible, or right.

## Ambiguity score

Points add up with caps, maximum 95, higher = vaguer: each ambiguous word
hit +3 up to +24; missing acceptance criteria — no section +10, no
measurable threshold anywhere +6, each requirement with no measurable
criterion +2 up to +10; each distinct undefined actor +4 up to +16; each
actorless passive +3 up to +9; each untestable statement +5 up to +20.
Empty text shows "—", not 0.

Sample results: clear sample 0/95 (defined actors, acceptance-criteria
section, 14-day and 2-second thresholds, observable results); vague sample
89/95 (24 ambiguous hits, no acceptance criteria or threshold, 5
requirements with no measurable criterion, 6 undefined actors, 1 actorless
passive, 6 untestable statements).

## Safety and privacy

- Single file, zero external resources: no external scripts, styles, fonts,
  images, or network calls. The only absolute URLs are the canonical/share
  meta tags for the planned public path.
- Strict CSP meta: `default-src 'none'` with only inline script/style
  allowed; `connect-src 'none'`, `form-action 'none'`, `base-uri 'none'`,
  and img/font/media/object/frame all `'none'`. Referrer `no-referrer`.
- Pasted text is rendered only via `textContent` / `createElement` — never
  `innerHTML` — so markup in pasted text displays as inert text.
- No storage, no tracking, no accounts. Clipboard is written only when the
  user clicks Copy questions (manual-copy fallback if refused).
- Samples are fictional; the file contains no personal data or secrets.

## Accessibility and layout

- Editorial warm-paper style matching claim-checker / evidence-table:
  Georgia serif, rust and green accents, breadcrumb, "Back to the Think Best
  cupboard" top and bottom, privacy footer, skip link. Dark mode follows the
  system preference with a manual toggle.
- Same colour palette as claim-checker, whose text/background pairs were
  computed at WCAG AA or better in both themes.
- Keyboard: native buttons/textarea, visible focus ring, Ctrl/Cmd+Enter to
  scan, focus moves to results on scan, `aria-live` summary.
- Touch: buttons at least 48px tall. 320px: fluid layout, buttons go
  full-width under 420px, long words wrap; `prefers-reduced-motion`
  respected.

## How to use

Open `index.html` in any modern browser (`file://` works; no server needed).
Load a sample or paste a spec, press **Find ambiguity**, then **Copy
questions** and send them back — or answer them in the spec with numbers,
named actors, and acceptance criteria.

## Tests run (2026-12-26)

- `node --check` on the extracted inline script: pass.
- Node harness running the in-page self-tests (13 assertions): clear sample
  0 (acceptance criteria + threshold found, defined actors unflagged, no
  untestable statements), vague sample 89 (24 ambiguous hits, 6 undefined
  actors, 1 passive, 5 requirements none measurable, 6 untestable), empty
  text score null, defined-actor and passive cases, questions generated,
  markup payload inert. All passed.
- External/unsafe pattern scan, HTML parse, CSP/meta/link checks: see the
  build report for the final scan results.
- Not done: live-browser visual render at 320px (layout is fluid by
  construction; a visual check is still worthwhile before any wider use).
