# Changelog Truth Checker (Tool 39)

public Think Best tool build — 2026-12-26 15:28 PST (America/Los_Angeles).
Supersedes: nothing (first build). Changed: initial version, including a
worked fictional example and in-page self-tests.

Status: PRIVATE. Not published. No index edit, no GitHub writes. Identity
gate and owner review must pass before anything here goes public.

## What it is

A single-file tool (`index.html`, zero external assets). Paste changelog
entries (one per line; bullets and markdown headings handled) and a commit
list (one subject per line; `git log --oneline` hashes and `feat:`-style
prefixes understood). It:

1. Reduces each line to content words (stopwords dropped, light stemming:
   fixed/fix, reports/report).
2. Matches each entry to its best commit: backed when they share at least
   2 content words covering at least 35% of the shorter line. Unbacked
   entries show their nearest commit and the shared words that fell short.
   Entries containing numbers with no match get an extra flag.
3. Flags breaking commits (`BREAKING`, `feat!:`-style markers, or
   remove/drop/rename/deprecate) that no entry matches, or whose matched
   entry does not label the change breaking/migration/action-required.
4. Lists commits no entry mentions, for the author to judge.
5. Shows a truth score and a copyable plain-text report.

Score: 60 points for the share of entries backed, 25 for the share of
breaking commits covered (full marks, vacuously, when there are none), 15
for the share of commits mentioned. No score when either list is empty.

Worked fictional example ("Harbour Notes 2.4.0", 5 entries, 6 commits):
truth score 56/100 — 3 of 5 entries backed, 2 unbacked (an unsourced 40%
speed claim and a dark-mode entry matching nothing), 1 of 2 breaking
commits covered, the missing one being a legacy XML API removal.

## Honest limits

- **Text matching only.** No repository access, no code reading, no
  verification. "Backed" means shared vocabulary, not that the change
  exists, works, or survived a revert. "Unbacked" may be true but worded
  differently from its commit.
- Synonyms do not match ("faster" will not find "cache"). That blindness
  is deliberate: the exercise is rewording until a stranger could line the
  two lists up, then reading the diff anyway.
- Breaking detection is keyword-based; a quiet behaviour change with a
  polite commit subject sails through.
- Input caps: 20,000 characters per box, 100 entries, 200 commits.
- All sample data is fictional; no personal information, no secrets.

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
  AA-checked palette. Keyboard: native controls, visible focus,
  Ctrl/Cmd+Enter to check, `aria-live` summary, focus to results. Touch
  targets at least 48px. Fluid 320px layout; reduced motion respected.

## Tests run (2026-12-26)

- `node --check` on the extracted inline script: pass.
- Node harness running the in-page self-tests: 14 of 14 pass, including
  the worked-example totals (5 entries, 6 commits, 3 backed, score 56,
  missing breaking change identified), heading/bullet stripping, hash
  parsing, `feat!:` breaking detection, stemming, one-shared-word
  rejection, and empty-side no-score.
- Pattern scan for external/unsafe constructs and an HTML parse check:
  see the build report for results.
- Not done: live-browser visual render at 320px (fluid by construction;
  worth a visual check before any wider use).
