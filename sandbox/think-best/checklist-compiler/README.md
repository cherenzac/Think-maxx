# Checklist Compiler (Tool 33)

public Think Best tool build — 2026-12-26 15:27 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version, including a
worked fictional example and in-page self-tests.

Status: PRIVATE. Not published. No index edit, no GitHub writes. Identity
gate and owner review must pass before anything here goes public.

## What it is

A single-file tool (`index.html`, zero external assets). Pick a domain
(product launch, incident response, hiring loop, trip/travel, software
release) and turn a risk dial (Low / Standard / High); it compiles a
checklist grouped into Core, Standard additions, and High-risk extras, each
item carrying a suggested owner role and relative timing. Items can be
ticked off, custom items added, and the result copied as markdown with
ticks, owners, and timing. A completeness score (ticked / total) and meter
update live.

Item counts: every domain compiles 6 items at Low and 10 at Standard; at
High, launch/incident/travel/release compile 14 and hiring compiles 13.

Worked example (fictional "Lantern Notes" launch, High risk): 14 items,
first 5 pre-ticked, completeness 36% (5 of 14).

## Honest limits

- A generic starting point, stated up top and in the markdown export. It
  knows nothing about the user's team, rules, or deadlines, and covers no
  regulated, safety-critical, or legal requirements.
- Risk is a dial set by feel; the tool cannot assess actual risk. High adds
  generic extras (rehearsals, fallbacks, independent checks), not the
  specific fallback a situation needs.
- Owners are suggested roles, not people. Completeness is ticks divided by
  items; ticking is not doing, and doing is not verifying.
- Nothing is stored; closing the tab loses the list unless markdown is
  copied. All example data is fictional; no personal information, no
  secrets.

## Checks

- In-page self-tests (button in Honest limits): 11 assertions over the pure
  logic — per-risk counts, monotonicity (higher risk never removes items),
  owner/timing on every item, unknown-domain and risk clamping, worked
  example 5/14 = 36%, markdown content. All pass in a Node harness
  (2026-12-26); one clamp bug found by the tests and fixed before delivery.
- `node --check` on the extracted script: pass. HTML parsed cleanly.
- Strict CSP meta (`default-src 'none'`, inline script/style only, connect/
  img/font/media/object/frame `'none'`), referrer `no-referrer`, skip link,
  breadcrumb + Back to the Think Best cupboard, canonical/OG/Twitter meta
  for the future sandbox URL. No external requests, storage, or tracking;
  the only URLs in the file are the canonical/OG ones.
- Dynamic text rendered with `textContent` only; no `innerHTML`, `eval`,
  fetch, or storage APIs (grep-verified). PII/secret scan of the folder:
  no hits.
- Keyboard and touch: native select/range/checkbox/buttons, 48px targets,
  visible focus, aria-live summary and copy feedback, labelled meter.
- AA light and dark (palette shared with Evidence Table; computed contrast
  minimum 6.22:1 across 14 foreground/background pairs), dark follows OS
  with manual toggle, single-column at 320px, reduced-motion respected.
- Not done: live-browser visual render at 320px (fluid by construction; a
  visual check is still worthwhile before any wider use).
