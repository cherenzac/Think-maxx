# Citation Auditor — Think Best (Tool 37, public Think Best tool)

- **Date:** 2026-12-26 15:29 PST (America/Los_Angeles)
- **Supersedes:** nothing — first local draft of this tool
- **What changed:** initial build, public Think Best toolly. No index edit, no GitHub
  writes, nothing published.
- **Files:** `index.html` (the whole tool, single file) and this `README.md`
- **Planned public path (not live):**
  `https://cherenzac.github.io/Think-maxx/sandbox/think-best/citation-auditor/`

Status: PRIVATE. Identity gate and owner review must pass before anything
here goes public.

## What it does

Paste text with its reference list (after a References / Bibliography /
Works Cited / Sources heading, one reference per line; bracket-numbered
entries are also recognised without a heading) and it:

1. Extracts in-text citations: numeric `[1]`, `[1,2]`, `[1-3]`, parenthetical
   author–year `(Marin, 2026)`, multiple citations `(Marin, 2026; Okafor, 2025)`,
   narrative `Marin (2026)`, bracket author–year `[Marin, 2026]`, incomplete
   forms `(Marin)` and `(2024)`, and DOIs. Plain parentheticals such as
   `(River Town)` are not counted as citations.
2. Checks **format consistency**: numeric mixed with author–year, comma before
   the year used only sometimes, `&` vs `and`, `et al.` punctuation, brackets
   vs parentheses, and mixed reference-entry styles.
3. Flags **missing year or author** in citations and in reference entries
   (`n.d.` / `forthcoming` / anonymous count as missing, to confirm they are
   deliberate).
4. Flags **uncited claim sentences** by keyword heuristics (numbers, study
   words, superlatives, absolutes, change verbs) with no citation in the
   sentence.
5. Matches citations to the reference list and flags **orphan references**
   (listed, never cited), **dangling citations** (cited, missing from the
   list, including year mismatches), numbering gaps / out-of-order first
   appearances, and duplicate entries.
6. Shows an **audit score** with a deduction breakdown and a copyable
   plain-text audit report. Two built-in samples, both fictional: clean
   (score 100) and messy (score 16, 12 issue items).

## Honest limits

- **Format check only. It does not verify that any source exists,** that a
  citation supports its sentence, or that a reference is real, relevant, or
  correctly quoted. No web access, no database, no lookup.
- Style guides differ. "Inconsistent" means mixed within the pasted text,
  never "wrong for your journal". Narrative and parenthetical author–year
  count as one style, as most guides allow both.
- Footnotes, endnotes, and styles without brackets or years in the text are
  invisible. Organisation authors and wrapped reference entries may be
  misread; one reference per line works best.
- Uncited-claim detection is keyword heuristics. Claims without those words
  are missed, and a citation in the next sentence does not clear the previous
  one. A clean audit means citations match each other, never that they are
  true.

## Audit score

Start at 100, subtract with caps: mixing numeric and author–year −15; each
format variant −5 up to −15; each incomplete citation −8 up to −24; each
uncited claim sentence −6 up to −24; each orphan reference −6 up to −18;
each dangling citation −8 up to −24; each reference missing year/author −6
up to −18; numbering/duplicates −5 each up to −10. No citations in
claim-like text −40; citations with no reference list −15 instead of
per-citation penalties. Floor 0; nothing to audit shows "—", not 100.

Sample results: clean sample 100/100 (3 citations, 2 references, 0 issues);
messy sample 16/100 (5 citations, 5 references, 12 issue items: mixed
styles, 2 format variants, 2 incomplete citations, 1 uncited claim,
2 orphans, 1 dangling, 2 reference gaps, numbering starting at [2]).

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
  user clicks Copy audit report (manual-copy fallback if refused).
- Samples are fictional; the file contains no personal data or secrets.

## Accessibility and layout

- Editorial warm-paper style matching claim-checker / evidence-table:
  Georgia serif, rust and green accents, breadcrumb, "Back to the Think Best
  cupboard" top and bottom, privacy footer, skip link. Dark mode follows the
  system preference with a manual toggle.
- Same colour palette as claim-checker, whose text/background pairs were
  computed at WCAG AA or better in both themes.
- Keyboard: native buttons/textarea, visible focus ring, Ctrl/Cmd+Enter to
  audit, focus moves to results on audit, `aria-live` summary.
- Touch: buttons at least 48px tall. 320px: fluid layout, buttons go
  full-width under 420px, long words wrap; `prefers-reduced-motion`
  respected.

## How to use

Open `index.html` in any modern browser (`file://` works; no server needed).
Load a sample or paste a draft plus its reference list, press **Audit
citations**, fix group by group, then **Copy audit report**. Then open every
source yourself — that part is not automated here.

## Tests run (2026-12-26)

- `node --check` on the extracted inline script: pass.
- Node harness running the in-page self-tests (14 assertions): clean sample
  100 (3 citations, 2 references, 0 issues), messy sample 16 (5 citations,
  5 references, 12 issue items, 1 uncited claim, 2 orphans, 1 dangling),
  empty/opinion text score null, narrative + parenthetical one style,
  consistent numeric style 100, no-reference-list flag, year-mismatch
  dangling + orphan, plain parentheticals not citations, duplicates flagged,
  markup payload inert. All passed. One bug found and fixed during testing:
  numbering that starts at [2] was double-counted as a gap.
- External/unsafe pattern scan, HTML parse, CSP/meta/link checks: see the
  build report for the final scan results.
- Not done: live-browser visual render at 320px (layout is fluid by
  construction; a visual check is still worthwhile before any wider use).
