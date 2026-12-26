# Meeting to Decisions — Think Best (public Think Best tool)

- **Date:** 2026-12-26 (America/Los_Angeles)
- **Supersedes:** nothing — first local draft (#31)
- **What changed:** initial build, public Think Best toolly. No GitHub writes, nothing published, index/cupboard untouched.
- **Files:** `index.html` (the whole tool, single file) and this `README.md`

## What it does

Paste meeting notes (up to 20,000 characters) and it extracts, line by line:

1. **Decisions** — `Decision:`/`Agreed:` prefixes or decided/agreed-to/approved/go-with phrasing.
2. **Actions** — `Action:`/`Todo:` prefixes, `@Name` owners, "Name to/will …", `owner:`, assigned-to, follow-up phrasing. Each action shows owner and date, flagging **no owner** / **no date**.
3. **Open questions** — `Question:` prefixes, lines ending in `?`, open-question/TBD phrasing.
4. **Not classified** lines, listed for a by-eye check rather than silently dropped.

Owners come from `@Name`, `owner: Name`, "assigned to Name", or a leading "Name to/will". Dates come from ISO dates, "by Friday"-style weekdays, and month-day forms, copied as written. A completeness stat (actions with owner + date) and a copyable markdown **decision receipt** keep the flags attached to the gaps.

Built-in sample is fictional (community bakery planning): 2 decisions, 3 actions (2 complete), 2 open questions.

## Honest limits

- Heuristics only. It does not understand the meeting, resolve disagreement, or know whether a "decision" was actually agreed. Implied or multi-line decisions are missed or misfiled.
- Dates are copied, not validated; "by Friday" stays "Friday" until a human pins the date.
- **Transcript privacy:** notes are often confidential. The tool runs locally with no upload or storage, but pasting and copying still need judgement — strip unneeded detail, check recipients before circulating the receipt.

## Safety and privacy

- Single file, zero external assets. Strict CSP meta: `default-src 'none'` with only inline script/style allowed; connect/img/font/media/object/frame/form-action/base-uri all `'none'`. Referrer `no-referrer`.
- User text rendered only via `textContent`/`createElement`, never as markup. No storage, tracking, or accounts; clipboard written only on Copy click, with a manual-copy fallback.
- Share meta (canonical/OG/Twitter) points at the future sandbox URL for this slug; nothing is published by this draft. Sample fictional; no personal data or secrets.

## Accessibility and layout

- Warm-paper editorial style matching sibling tools; dark mode follows system preference with a manual toggle; colour pairs inherited from the evidence-table palette (AA in both themes).
- Keyboard: native controls, visible focus ring, skip link, Ctrl/Cmd+Enter to extract, focus moves to receipt, `aria-live` summary. Touch targets ≥44px (buttons 48px). Fluid to 320px; reduced-motion respected.

## How to use

Open `index.html` in any modern browser (`file://` works). Load the fictional sample or paste notes you are allowed to process, extract, fix owner/date gaps, copy the markdown receipt.

## Tests run (2026-12-26)

- Inline self-tests (also runnable in-page): sample counts (2/3/2, 2 of 3 complete), owner/date extraction, ownerless flag in markdown, empty input, question-mark lines, markup preserved as inert text, bullet stripping.
- Node extraction of the inline script + `node --check`; grep scan for external/unsafe patterns and PII/secrets in this folder. Results in the handoff report.
- Not done: live-browser visual render at 320px (fluid by construction; worth a visual check before any wider use).
