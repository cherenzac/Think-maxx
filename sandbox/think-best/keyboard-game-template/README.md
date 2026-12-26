# Keyboard Game Template

public Think Best tool build — 2026-12-26 14:42 America/Los_Angeles (PT).
Supersedes: nothing (first build). Changed: initial version.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file playable mini grid game (`index.html`, zero external assets)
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
