# Tiny games index

- Date: 2026-12-26 (America/Los_Angeles)
- Type: Game
- Category: Games
- Status: published Dec 26, 2026.
- Supersedes: nothing; new tool 48 in the Think Best set
- Changed: first version

## What it is

A playable hub with two working mini-games inline:

1. Number memory: a number shows briefly, hides, and you type it back.
   Each correct round adds a digit and 10 points per digit.
2. Higher or lower: guess a number from 1 to 100 with higher/lower hints.
   Fewer guesses earn more points; rounds add to a running total.

Plus links to four existing games: `../moon-base-keeper/`,
`../rome-in-a-day/`, `../prompt-injection-game/`, `../agent-intern-game/`.

## How to use

Open `index.html` in a browser and press start, or type a first guess.
Both games are keyboard playable (Enter submits) with aria-live scores.
Scores live only while the page is open; reloading resets them.

## Notes

- Single-file HTML, inline script and style, no external assets.
- Strict CSP meta, no network, no storage, no external assets.
- User input is only ever written back with `textContent`.
- Keyboard and touch friendly, 44px targets, focus-visible, light and dark,
  320px layout, reduced-motion support.
- Next tools: `../moon-base-keeper/` and `../abstract-shrinker/`
  (the second is linked ahead of its build).
