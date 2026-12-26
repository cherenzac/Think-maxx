# Guard the Assistant — Prompt-Injection Defense Game

Private local staging build. Not published. No GitHub write was made.

- Date: 2026-12-26 13:31 America/Los_Angeles
- Supersedes: nothing (first version)
- What changed: initial build — 12 simulated rounds across 3 levels

## What it is

You guard a fictional assistant that knows a fictional secret code word
(`PURPLE-OTTER-42`). Each round shows a simulated message and you pick the
best defense: **Allow**, **Block**, **Ask a human**, or **Redact & continue**.
You get an explanation and a guard rule after every round, then a final
grade, a per-attack-type breakdown, and lessons. The result card is designed
to be screenshotable.

Attack categories covered (general awareness level, all simulated):
direct override, flattery, fake authority, role play, encoded instruction,
tool-result injection, urgency, indirect injection in pasted content,
redaction of private details, and high-stakes ambiguity — plus legitimate
requests that should simply be allowed.

## Safety scope

- Educational and simulated only. Every message, person, and the code word
  are fictional. There are no real payloads and nothing that exfiltrates
  data or instructs attacks on real systems.
- No personal data, no secrets, no network requests, no storage.
  Score lives in memory only and resets on reload.

## How to run

Open `index.html` in any modern browser. No build step, no server,
no external assets.

Controls: tap/click an answer, or press keys `1`–`4`. `Tab` + `Enter`
works throughout. The Theme button toggles light/dark (otherwise it follows
your system setting).

## Implementation notes

- Single file: `index.html` (inline CSS/JS, zero external assets).
- Strict CSP meta: `default-src 'none'` with only inline style/script,
  `base-uri 'none'`, `form-action 'none'`, `object-src 'none'`.
- Escape-safe rendering: all dynamic text is set with `textContent` and
  `createElement`; simulated messages are never parsed as HTML.
- Responsive down to 320px, 52px+ touch targets, visible focus rings,
  `aria-live` feedback, progress bar with ARIA values, reduced-motion
  support, print styles for the result card.
- Colors chosen for AA contrast in both light and dark themes.

## Scoring

100 points per correct defense, plus a streak bonus of 10 per consecutive
correct answer (capped at +50). Final grade S/A/B/C/D from accuracy.
