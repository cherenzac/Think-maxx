# Abstract shrinker — Think Best (private local draft)

- **Date:** 2026-12-26 18:00 PST (America/Los_Angeles)
- **Supersedes:** nothing — first local draft of this tool (tool 42)
- **What changed:** initial build, staged privately. Files only; no GitHub writes, nothing published.
- **Files:** `index.html` (the whole game, single file) and this `README.md`
- **Type / category:** Game · Games

## What it does

Three rounds of shrinking a bloated fictional abstract to a target word
count while keeping every required keyword:

1. Level 1 · warm-up — library app abstract, 54 words down to 35 or fewer;
   keywords: library, reminder, overdue, students.
2. Level 2 · tighter — garden sensors abstract, 43 words down to 30;
   keywords: garden, sensors, water, yield.
3. Level 3 · ruthless — ferry timetable abstract, 42 words down to 24;
   keywords: ferry, timetable, delays, passengers.

Live word count and per-keyword present/missing chips update as you type.
Scoring is out of 100: brevity (50) pays full marks at or under target but
above half of it, fades as you go over target, and also fades below half the
target so deleting everything does not win; coverage (50) pays per required
keyword still present (whole-word, case-insensitive). A total of 80 or more
clears the round and enables the Next level button. Best score this visit is
shown. The worked example shrinks level 1 to 29 words for a score of 100;
dropping "overdue" instead scores 88.

## Honest limits

- The score counts words and keywords only. It cannot judge sense, style, or
  fidelity to the original.
- Keyword matching is literal: synonyms score as missing, keyword-stuffed
  nonsense scores as present.
- All abstracts are fictional. Real abstracts carry methods, caveats and
  numbers that sometimes must stay; the game trains cutting, not judgment.
- Scores live only in the tab; reloading resets the best score.

## Safety and privacy

- Single file. No external references at all; no scripts, images, fonts, or network calls.
- CSP meta: `default-src 'none'` with only inline script/style allowed;
  connect/media/object/frame/form-action/base-uri `'none'`, font `data:` for the shared site fonts.
- User input is rendered only via `textContent` / `createElement`, never as
  markup. No storage, no tracking, no accounts.
- Sample abstracts are fictional; the file contains no personal data.

## Accessibility and layout

- Solid-color hero, sentence-case labels, 14px radius, pill buttons only, no
  shadows. Serif headings/reading (Source Serif 4 stack), sans UI (Source
  Sans 3 stack).
- Light and dark themes via `prefers-color-scheme`, AA contrast pairs.
- Keyboard and touch: native controls, 44px minimum targets, visible
  focus, `aria-live` word count and score result, breadcrumb and back link.
- Fluid layout for 320px widths; `prefers-reduced-motion` respected.
- Demo controls sit directly under the hero; worked fictional example and
  honest-limits sections follow. Next tools: Prompt golf, Tone lock.

## Tests run (2026-12-26)

- `node --check` on the extracted inline script: pass.
- Node logic tests (shared run with Meeting claim log, 27 assertions total
  across both tools; this tool's share): three levels, each starting over
  target with all keywords present, worked example is 29 words scoring 100,
  dropping "overdue" scores 88 (coverage 38), empty text scores 0,
  keyword matching case-insensitive and whole-word, over-target and
  too-short brevity penalties, cleared verdict. All passed; testing caught
  and fixed two wrong word counts in the worked example (54 not 57 starting
  words, 29 not 30 for the shrink).
- File size under 35KB; PII scan clean (see build report).
- Not done: live-browser visual render at 320px.
