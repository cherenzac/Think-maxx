# Rome in a Day (Game 20)

public Think Best tool build — 2026-12-26, America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.
Updated 2026-12-26 14:41 America/Los_Angeles: worked-example section added before the footer; no logic changed.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file game (`index.html`, zero external assets): govern the invented
province of Valdoria for 20 years. Each year a petitioner brings a problem and
you choose A, B, or C. Four meters — treasury, grain, order, legitimacy — move
with every decision, plus a small yearly consumption. Arrow hints show which
meters rise or fall before you commit; exact numbers appear in the chronicle
after. Any meter at zero ends the governorship early with its own ending;
surviving 20 years earns an honored retirement, a grade (S–D), and a score.
The deck holds 24 original petitioner cards; a seeded shuffle deals 20 per run,
so the same seed replays the same reign. The chronicle is copyable plain text.

## Honest limits

- Historically flavored, not a history lesson: systems like grain supply,
  patronage, and military pay are real in outline, but every person, place,
  and event is fictional and the numbers are tuned for tension, not accuracy.
  Do not cite this game as history.
- Petitioners do not remember past decisions; each card stands alone.
- Nothing is saved: closing the page loses the reign and the chronicle.

## Checks (2026-12-26)

- `node --check` on the extracted script: pass.
- Logic simulation, 1,000 seeds: random play wins 12.7% (average end year
  16.3; main causes of collapse: treasury, then grain); a greedy
  meter-balancing strategy that sees exact deltas wins 93.5% — a human player
  sees only arrow hints, so real play sits between those numbers. Always
  choosing A or always C never survives; always B wins 66.2%. All four
  collapse endings are reachable. Deck validation: 24 cards, 3 choices each,
  all deltas bounded.
- Strict CSP meta tag, no external requests, no storage, no tracking.
- Keyboard (A/B/C or 1/2/3) and touch: native buttons, 44px targets, visible
  focus, aria-live result and year updates, meters labelled in text.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- No personal information, no secrets, fictional data only.
