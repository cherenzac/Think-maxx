# Moon Base Keeper (Game 19)

ThinkMax Think Best tool — 2026-12-26, America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.
Updated 2026-12-26 14:41 America/Los_Angeles: worked-example section added before the footer; no logic changed.

Status: published Dec 26, 2026.

## What it is

A single-file game (`index.html`, shared site font stylesheet only, no other external assets) about keeping a fictional
three-dome moon base alive for 14 sols. Five meters — oxygen, water, power, food,
morale — drain a little each sol; you pick one of five jobs (repair, ration and
recycle, explore for ice, rest, message home), then a seeded event lands. Survive
all 14 sols for a grade (S–D) and score; any meter at zero ends the run with the
cause named. The three domes are simple CSS shapes, and every fact they hint at is
also written in text ("Domes in text: habitat…, greenhouse…, power dome…"), so no
information lives only in the picture. Crew (Fern, Bolt, Sable) and the base are
invented. Same seed = same event order, so a run can be replayed with a new plan.

## Honest limits

- A small fictional game, not a life-support model; numbers are tuned for
  tension, not realism.
- One job per sol is a simplification; there is no walking between domes.
- Events are a shuffled fixed deck of 14, so a seed only changes their order.
- Nothing is saved: closing the page loses the run and the seed.

## Checks (2026-12-26)

- `node --check` on the extracted script: pass.
- Logic simulation, 1,000 seeds: random play wins 34.8% (main cause of loss:
  oxygen); a greedy meter-balancing strategy wins 100%; always choosing
  "message home" loses on sol 7 (power). Same seed reproduces the same deck.
- Strict CSP meta tag, no external requests, no storage, no tracking.
- Keyboard (1–5) and touch: native buttons, 44px targets, visible focus,
  aria-live log and result banner, meters labelled in text.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- No personal information, no secrets, fictional data only.

## Audit B fixes — 2026-12-26 21:17 America/Los_Angeles
Supersedes: earlier check claims in this README where they conflict.
Changed: shared accessibility/print/export layer (system body font, 16px inputs,
no shadows/gradients in rendered hero/next cards, forced-colors and print styles,
reduced-motion hard stop, noscript note, download/print for readonly exports,
share button never copies a local file path, theme button state synced to OS
dark mode) plus tool-specific high-severity fixes from the slice-B audit
(shortcut modifier guards, secret-pattern coverage, CRLF diffs, real calendar
dates, finite cost caps, markdown-export escaping, unicode handling, input caps
and focus management where applicable). Published Dec 26, 2026.
Retest: all inline scripts pass `node --check`; exported/pure self-tests re-run.
