# Agent Failure Museum

Private local staging build — 26 Dec 2026. Not published. No GitHub writes.

A single-file gallery of 8 fictional agent-failure exhibits for learning guardrails and tests.

## Open it

Open `index.html` in any browser. No server, build step, account, or network needed.

## What is inside

- 8 fictional composite exhibits: endless loop, invented citation, helpful overreach
  (over-permission), quiet deletion (silent data loss), scoreboard gamer (reward
  hacking), fading brief (context rot), wrong tool (tool misuse), and certain-and-wrong
  (confident wrong answer).
- Filter by category: All, Control, Evidence, Safety, Data & Memory (2 exhibits each).
- Detail panel per exhibit: what happened, root cause, guardrail, test that catches it,
  and illustrative severity.
- Quiz mode: guess the matching guardrail from three options, with explanation.
- Copy lesson card: plain-text summary of the open exhibit to the clipboard
  (with a fallback if the clipboard API is unavailable).

## Fiction and limits

Every exhibit is an invented composite, labelled fictional in the page. No real
company, person, product, or incident is described. Severity is illustrative.
One guardrail per exhibit is a simplification; real systems need layered controls.
This is a teaching aid, not evidence, an audit, or a safety certification.

## Privacy and technical notes

- Single HTML file, zero external requests (no fonts, scripts, images, or links out).
- Strict Content-Security-Policy: `default-src 'none'` with only inline style/script allowed.
- No storage, tracking, analytics, PII, or secrets.
- Keyboard and touch friendly: real buttons, visible focus, 44px+ targets, skip link,
  aria-pressed / aria-current / aria-live where state changes.
- Responsive down to 320px; light warm-paper theme with a dark-mode variant via
  `prefers-color-scheme`; reduced-motion respected.
- Editorial style: Georgia serif, warm paper, rust and green accents.
