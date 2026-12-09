# Retry Lab

An interactive browser demo of test-guided retry on five ordinary synthetic
JavaScript bug-fix tasks (boundary conditions, parsing, sorting, state
updates).

## The question

When does one retry earn its keep? Each task gets a first patch, a test
result, and at most one bounded retry. The same first attempt feeds both the
baseline path (stop after the first patch) and the retry path (one retry),
and a fixed scorer — the same hidden tests for both paths — decides the
final comparison.

## What it shows

- Five tasks, each with its own trace: first patch → feedback test result →
  one retry → outcome, with the test result and a patch excerpt behind each
  outcome.
- Per-task outcome: solved on the first try, rescued by the retry, or still
  unresolved. Across the five tasks: 1 solved first try, 3 rescued by retry,
  1 unresolved.
- Totals across all five tasks, plus token and latency figures labeled
  clearly as illustrative.
- Data source: **Simulated**. These are fixtures, not measured model runs.

## How to open it

Open `index.html` in any modern browser. No build step, no server, no
external dependencies, works offline.

## How to use it

- Before picking a task, the page shows the core question, the five tasks,
  and the overall baseline-vs-retry comparison.
- Click a task (or press its number) to walk its trace.
- Use the **Next step** / **Previous step** buttons, or the arrow keys, to
  step through the trace.
- Press **Esc** (or the "All five tasks" button) to return to the overview.

## Keyboard controls

- `1`–`5` — pick a task
- `←` / `→` (or `↑` / `↓`) — step through the trace
- `Esc` — back to the overview

## Files

- `index.html` — the whole demo, self-contained (inline CSS and JavaScript,
  no external references)
- `README.md` — this file
