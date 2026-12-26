# Code Scorecard

Private local staging build, Dec 26, 2026. Not published. No GitHub write was made for this project.

A single-file tool that scores pasted code 1–5 on six dimensions and explains why, with line references.

## Use

Open `index.html` in any modern browser. No server, build step, account, or network needed.

1. Paste code, or load the fictional good / messy sample.
2. Pick a strictness: gentle, standard, or strict.
3. Press **Score my code**.
4. Screenshot the summary card, or press **Copy summary** for a plain-text version. Neither contains your pasted code.

## What it scores

| Dimension | Heuristics |
|---|---|
| Readability | Line length vs threshold, comment ratio, blank-line grouping, mixed tabs/spaces, TODO/FIXME markers, unexplained numbers |
| Complexity | Decision points per function (if/for/while/case/catch, `&&`, `\|\|`, ternaries), nesting depth from indentation, function length, parameter count |
| Naming | Vague names (`data`, `temp`, `stuff`, …), single/two-letter names (loop counters excepted), very long names, mixed snake_case/camelCase |
| Error handling | Empty catch blocks, log-only catches, `JSON.parse` / `fetch` / async-await without error handling, missing `response.ok` check, no validation at all |
| Testability | Direct DOM/window/storage/clock/random/environment access, leftover `console.log`, long or many-parameter functions |
| Security smells | `eval` / `new Function`, `innerHTML` assignment, `document.write`, hardcoded credential shape, SQL string concatenation, shell execution, unsafe deserialization, `__proto__`, MD5/SHA1, string `setTimeout`, plain `http://`, `Math.random` near tokens/secrets |

Scores start at 5 and deduct per finding (minor 0.4, major 0.9, critical 1.5), scaled by strictness, rounded to the nearest 0.5, floored at 1. Findings are capped at 8 per dimension so one repeated pattern cannot flood the list.

## Strictness dial

| Setting | Gentle | Standard | Strict |
|---|---|---|---|
| Line length | 120 | 100 | 80 |
| Function length | 60 | 40 | 25 |
| Decision points / function | 15 | 10 | 6 |
| Nesting depth | 5 | 4 | 3 |
| Parameters | 6 | 5 | 4 |
| Deduction multiplier | 0.6× | 1.0× | 1.4× |
| Min. comment ratio | 3% | 5% | 10% |

## Privacy and safety

- Client-side only. Pasted code is never sent anywhere and never stored (no local/session storage, no cookies).
- Zero external assets: no scripts, stylesheets, fonts, or images are loaded. The only URLs in the file are inside the fictional messy sample text, which is displayed in the textarea and never executed or fetched.
- Strict Content-Security-Policy meta: `default-src 'none'` with only inline script/style allowed, so the page cannot make network requests even if the pasted code tried.
- Pasted code is rendered exclusively via `textContent` / `createTextNode`. It is never inserted as HTML, so markup in a paste cannot execute or alter the page. (The words `eval`, `innerHTML`, etc. appear only as detection patterns and inside the fictional sample string.)
- Sample code is fictional. The "hardcoded-example" password in the messy sample is not a real credential; it exists so the security heuristic has something to flag.

## Accessibility

- Labelled textarea, fieldset/legend for the strictness radio group, `aria-live` status announcements, visible focus outlines.
- Touch targets at least 44px tall; layout works down to 320px wide.
- Dark mode via `prefers-color-scheme`; text/background pairs chosen for WCAG AA contrast in both schemes.
- Scores are shown as numbers and words (good / mixed / weak), never by color alone.

## Honest limits

This is a heuristic pattern matcher, not a compiler, linter, type checker, or security audit. It does not truly parse any language: patterns can match inside comments and strings, indentation is used as a proxy for nesting, function length is estimated from the next function start, and whole classes of bugs (logic errors, race conditions, auth flaws, dependency vulnerabilities) are invisible to it. Absence of findings means "these patterns did not match", not "this code is correct or safe". Use your real linter, tests, and review process for decisions that matter.

## Files

- `index.html` — the whole app (markup, styles, analysis, samples).
- `README.md` — this file.

Changed 2026-12-26 14:42 PT: added a fictional worked-example section (scenario, step-by-step, expected output) after Honest limits, at the end of the main content (this page has no footer element). No logic, CSP, or data changes.
