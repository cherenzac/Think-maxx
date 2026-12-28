# Context rot checker

ThinkMax Think Best · Dec 27, 2026

## Status

- Published Dec 27, 2026.
- Supersedes: nothing. First staged version.
- Category: Trust & Safety · Tool

## What it is

Paste a long context file, memory note, or system prompt. The checker
reports duplicate lines and repeated 3-line blocks, stale or far-future
dates, fields carrying two different numbers, near-duplicate capitalized
names, TODO-style markers, and length statistics, rolled into a 0-100 rot
score where every point carries a written reason.

## Hard rules

- Heuristic lint only. It never edits, merges, or deletes text, and it
  cannot say which conflicting value is correct.
- Nothing is sent or stored. Analysis runs in the page; user input is
  rendered with `textContent` only.
- Input is capped at 60,000 characters and 4,000 lines; duplicate and
  name checks use hash maps and first-letter buckets, not pairwise scans
  over the whole text.
- The sample (Project Lantern) is fictional.

## Self-tests

Inline `runSelfTests()` in the page logic, verified under Node by
extracting the LOGIC block: 10 checks covering duplicate counting, stale
and fresh dates, number conflicts (including comma formatting),
near-duplicate names, clean-text scoring, the input cap, and the
fictional sample landing in the rotting band.

## How to view

Open `index.html` in a browser directly from disk. No server, build step,
or network access is needed. The shared `../../assets/fonts.css` link is
expected once integrated into the Think Best tree.
