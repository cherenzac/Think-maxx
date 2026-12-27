# Benchmark honesty index

ThinkMax Think Best tool 43. Type: Article. Category: Trust & Safety.
Published Dec 26, 2026.

An interactive checklist that grades how honestly a benchmark claim is
reported, across six dimensions: contamination, variance, held-out set,
cost, cherry-picking, and reproducibility. Twelve items score 2 (yes,
disclosed), 1 (partly), or 0 (no or unknown). The page shows a letter
grade (A at 90%+, F under 50%), per-dimension bars, and a generated
"what to ask next" list, one question per gap.

Includes two fictional presets (a strong claim scoring 22/24 and the
worked-example weak claim scoring 11/24), a worked fictional example,
a grade-reading guide, and an honest-limits section. All claims, models,
and numbers are fictional; no real vendor scores appear anywhere.

## Files

- `index.html` — single-file page. Inline CSS and JS only, with no external assets. Strict CSP meta, canonical and
  Open Graph / Twitter meta, solid-color hero, breadcrumb back to the
  Think Best cupboard.
- `README.md` — this file.

## Privacy and safety

No network calls, no storage, no external assets. The optional claim label is echoed with `textContent`
only and never leaves the page. No personal data of any kind.

## Accessibility

Keyboard and touch friendly with 44px targets, visible focus,
`aria-live` results, fieldset/legend grouping, AA contrast in light and
dark, usable at 320px, and reduced-motion support.

## Limits

Grades reporting honesty, not correctness. It cannot detect undisclosed
contamination or cherry-picking, and its weights are a judgment call;
the dimension bars matter more than the letter.

## Next tools

- `../ai-evals-atlas/` — AI evals atlas
- `../claim-checker/` — Claim checker
