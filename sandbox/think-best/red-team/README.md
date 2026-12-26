# Red Team — Think Best (public Think Best tool)

- **Date:** 2026-12-26 (America/Los_Angeles)
- **Supersedes:** nothing — first local draft (#32)
- **What changed:** initial build, public Think Best toolly. No GitHub writes, nothing published, index/cupboard untouched.
- **Files:** `index.html` (the whole tool, single file) and this `README.md`

## What it does

Describe a plan (up to 5,000 characters) plus its riskiest assumption, and it runs a structured pre-mortem across eight fixed categories: People & adoption, Time & scope, Money & resources, Technical & operational, External & dependencies, Communication & trust, Safety/legal & ethics, Unknowns & assumptions.

- Each category lists three "it failed because…" failure modes. Keyword matches in the plan mark a category **keyword-nudged** and break ranking ties.
- Per category: **severity** and **likelihood** dials (1–5 selects, keyboard/touch friendly); risk = severity × likelihood (of 25, banded low/medium/high).
- Per category: a three-item **mitigations checklist** — tick only what you will actually do.
- A copyable markdown **red-team receipt** ranks categories by risk, carries failure modes and ticked/unticked mitigations, and labels unticked items as open exposure. Dials and ticks refresh the receipt live.

Built-in sample is fictional (neighbourhood tool library launch on a grant, volunteer-staffed).

## Honest limits

- **Generic prompts, not expert review.** Fixed templates lightly nudged by keywords; no domain knowledge, no fact-checking, no safety certification. Not a substitute for a knowledgeable reviewer, especially for medical, legal, financial, or safety-critical plans.
- Risk numbers are the user's own dials multiplied — a sorting aid for argument, not a measurement. A quiet receipt means low dials, not a sound plan.
- Keyword nudges are shallow in both directions (missed triggers, irrelevant nudges).

## Safety and privacy

- Single file, zero external assets. Strict CSP meta: `default-src 'none'` with only inline script/style allowed; connect/img/font/media/object/frame/form-action/base-uri all `'none'`. Referrer `no-referrer`.
- User text rendered only via `textContent`/`createElement`, never as markup. No storage, tracking, or accounts; clipboard written only on Copy click, with a manual-copy fallback.
- Share meta (canonical/OG/Twitter) points at the future sandbox URL for this slug; nothing is published by this draft. Sample fictional; no personal data or secrets. Keep confidential plan details out of shared receipts.

## Accessibility and layout

- Warm-paper editorial style matching sibling tools; dark mode follows system preference with a manual toggle; colour pairs inherited from the evidence-table palette (AA in both themes).
- Keyboard: native controls and labelled selects, visible focus ring, skip link, Ctrl/Cmd+Enter to run, focus moves to results, `aria-live` summary. Touch targets ≥44px (buttons/selects 48px). Fluid to 320px; reduced-motion respected.

## How to use

Open `index.html` in any modern browser (`file://` works). Load the fictional sample or describe your plan, run the pre-mortem, set honest dials, tick real mitigations, copy the receipt.

## Tests run (2026-12-26)

- Inline self-tests (also runnable in-page): eight categories, keyword triggers on sample/empty plan, risk multiplication and dial clamping, risk bands, ranking, receipt order/counts/limit wording.
- Node extraction of the inline script + `node --check`; grep scan for external/unsafe patterns and PII/secrets in this folder. Results in the handoff report.
- Not done: live-browser visual render at 320px (fluid by construction; worth a visual check before any wider use).
