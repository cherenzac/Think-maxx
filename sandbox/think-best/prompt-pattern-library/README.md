# Prompt pattern library

Published Dec 26, 2026.

- **Built:** 2026-12-26 17:59 PT (America/Los_Angeles)
- **Supersedes:** nothing — first version
- **What changed:** initial single-file tool plus this note
- **Files:** `index.html` (the whole tool), `README.md` (this note)
- **Type / category:** Template / Agents at Work (Think Best no. 46)

## What it is

Five prompt patterns, each with fields to fill, a live-generated copyable
prompt, and an honest note on when the pattern fails:

1. Role, task, constraints
2. Few-shot examples
3. Critique loop
4. Decomposition
5. Output contract

Every pattern is pre-filled with the same fictional worked example (a
neighborhood bakery's Saturday menu), can be reset to that example or
cleared to placeholders, and warns about empty or very short fields,
superlatives, and open-ended phrases. Character and word counts update as
you type. A comparison table covers which pattern to reach for and how
each one fails.

## Honest limits

A pattern organizes a prompt; it does not add knowledge or fix a wrong
premise. The templates are starting points, not model-specific tested
recipes. Longer is not better: conflicting fields force the model to pick
a winner you did not choose.

## Privacy and safety

Single HTML file, strict CSP meta, no network calls, no storage, no
external assets beyond the no external assets. User input is
inserted with `textContent` only. No personal names, emails, or places.
Next tools linked: prompt golf, prompt regression.
