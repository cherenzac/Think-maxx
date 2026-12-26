# PR Risk Receipt — Think Best #35 (public Think Best tool)

- **Date:** 2026-12-26 15:28 PST (America/Los_Angeles)
- **Supersedes:** nothing — first local draft of this tool
- **What changed:** initial build, public Think Best toolly. No index edit, no GitHub writes, nothing published.
- **Files:** `index.html` (the whole tool, single file) and this `README.md`
- **Future share URL (not live):** https://cherenzac.github.io/Think-maxx/sandbox/think-best/pr-risk-receipt/

## What it does

Paste a PR description plus diff summary stats (e.g. "12 files changed, 340
insertions, 90 deletions", or "+340 / -90") and it:

1. Parses file/line counts when stated; unstated size scores as unknown, not safe.
2. Detects mentioned areas (auth/security, payments/billing, database/migration,
   infra/config/deploy, public API, dependencies, cache/queue/async,
   user-facing UI, docs) and estimates a **blast radius**: narrow / moderate /
   wide / very wide — or **unknown** when no area keywords are found.
3. Computes a **risk score 0–100** (higher = riskier) with a full point-by-point
   breakdown: base, diff size, file count, sensitive areas (capped at 35),
   missing tests/rollback/flag/monitoring, breaking/hotfix/TODO wording, minus
   credit for mentioned safeguards. Docs-only changes waive tests/rollback penalties.
4. Builds a tickable **safeguards checklist**: tests, rollback, feature
   flag/canary, monitoring, migration safety, reviewer/owner, why — each marked
   present / missing / check with the question to ask.
5. Writes a **copyable merge receipt** (score, blast radius, breakdown,
   checklist state, decision line, reviewer/watch blanks) that carries the
   heuristic warning with it.

Two built-in samples, both fictional: a risky hotfix (risk 100/100, blast
"very wide") and a careful flagged UI change (risk 0/100, blast "narrow").

## Honest limits

- **Heuristic over words; it cannot see real code.** No diff reading, no CI, no
  system knowledge. The score prompts review questions; it is never a merge decision.
- Negation is only partly handled: "no tests" counts as missing, but
  "no auth changes" still registers the auth area.
- Mentioning a safeguard earns credit whether or not it is true. A terse
  careful PR scores worse than a well-described risky one — by design, the fix
  is a better description, then verification in the code.

## Safety, privacy, accessibility

- Single file, zero external resources; strict CSP meta (`default-src 'none'`,
  inline script/style only, connect/img/font/media/object/frame `'none'`,
  `form-action 'none'`, `base-uri 'none'`), `referrer: no-referrer`, skip link,
  breadcrumb + "Back to the Think Best cupboard", share meta for the future URL.
- User input rendered only via `textContent`/`createElement`; no `innerHTML`,
  no network, no storage, no tracking. Clipboard only on Copy click, with fallback.
- Claim-checker warm-paper palette; computed contrast ≥ 7.92:1 for checked
  pairs in light and dark (AA+). Dark follows OS with manual toggle.
- Keyboard: native controls, visible focus, Ctrl/Cmd+Enter to score, focus to
  results, `aria-live` summary. Touch targets ≥ 44–48px. Fluid to 320px
  (buttons full-width under 420px), `prefers-reduced-motion` respected.
- Samples fictional; no personal data or secrets.

## Tests run (2026-12-26)

- Extracted inline script: `node --check` pass; in-page self-tests 10/10 via
  Node harness (risky 100/very wide, careful 0/narrow, stats parsing incl.
  `+120 / -18`, unknown size/blast, "no tests" missing, empty text > 0,
  receipt warning + decision line, docs-only typo fix scores 10, markup inert).
- Scan for `innerHTML`, `fetch(`, XHR, storage, `eval(`, `document.write`,
  WebSocket, `@import`, `url(`, external script/img: no hits. Only URLs are
  canonical/og share meta; hrefs are `#main`, `../../`, `../`.
- HTML parsed cleanly; all `getElementById`/`for`/aria references resolve.
- Not done: live-browser visual render at 320px (fluid by construction).
