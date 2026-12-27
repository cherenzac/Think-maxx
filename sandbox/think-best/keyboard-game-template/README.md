# Keyboard Game Template

ThinkMax Think Best tool — 2026-12-26 14:42 America/Los_Angeles (PT).
Supersedes: nothing (first build). Changed: initial version.

Status: published Dec 26, 2026.

## What it is

A single-file playable mini grid game (`index.html`, shared site font stylesheet only, no other external assets)
that doubles as a template for keyboard-first browser games:

- **Gem Collector:** move on a grid, avoid walls, collect every gem in as few
  steps as possible. Blocked moves (wall or edge) do not count as steps.
- **Keyboard first:** focus the board, move with arrow keys or WASD; arrows
  are captured only while the board has focus. A 56px touch/mouse D-pad
  covers touch users. Every move is announced via an aria-live status line
  with column, row, step count, and gems left.
- **Deterministic boards:** same seed + settings = same board. Generation
  retries nearby seeds until a flood-fill proves every gem reachable.
- **Template controls:** grid size (6/8/10), gem count (3/5/8), board seed,
  wrap-around-edges toggle, apply/restart/new-board, and copy-config as JSON.
- Template notes (reskin, rules as a pure `move(state, dir)` function,
  levels as configs, the accessibility contract), a worked example, honest
  limits, and in-page self-tests.

## Honest limits

- A template demo, not a full game: no enemies, timer, sound, levels, or
  saved progress. Best win lives only in the page visit.
- Reachable boards are not necessarily well-designed boards.
- Screen-reader feedback is position/counts, not a full spoken map.

## Checks

- Strict CSP meta tag, referrer `no-referrer`, no external requests, no
  storage, no tracking.
- Keyboard and touch: focusable board with visible focus, native
  selects/inputs/buttons, 44px+ targets (56px D-pad), aria-live status,
  text board description; 320px layout holds.
- Dark mode follows the OS, with a manual toggle; reduced-motion respected.
- Dynamic text rendered with `textContent`; no personal information, no
  secrets, fictional data only.
- Self-tests: 10 pure-logic checks run on load in the page (seed
  determinism, reachability, wall/edge blocking, wrap, collection, win,
  immutability) and were also run in Node against the extracted script:
  10/10 passed on 2026-12-26. A BFS solver also completed the default
  board (8×8, 5 gems, seed 7) in 27 steps, confirming it is winnable.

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
