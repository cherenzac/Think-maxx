# Local-first AI index

ThinkMax Think Best tool 44. Type: Tool. Category: Trust & Safety.
Published Dec 26, 2026.

A quiz/checklist that evaluates whether an AI tool is truly local-first,
across six dimensions: data flow, account, offline, export, control,
and longevity. Twelve items score 2 (yes), 1 (partly), or 0 (no or
unknown). The page shows a verdict from "Truly local-first" down to
"Cloud tool", per-dimension bars, and a generated list of questions to
ask the vendor, one per gap. A tool whose content leaves the device
cannot earn the top two verdicts regardless of score.

Includes three generic archetype presets (notebook on your laptop
22/24, self-hosted server you run 19/24, cloud assistant with offline
cache 6/24), a worked archetype comparison, five self-run tests
(airplane mode, signed out, export, delete, shutdown), and an
honest-limits section. Archetypes are invented; no claims are made
about any real vendor.

## Files

- `index.html` — single-file page. Inline CSS and JS only, with no external assets. Strict CSP meta, canonical and
  Open Graph / Twitter meta, solid-color hero, breadcrumb back to the
  Think Best cupboard.
- `README.md` — this file.

## Privacy and safety

No network calls, no storage, no external assets. The optional tool label is echoed with `textContent`
only and never leaves the page. No personal data of any kind.

## Accessibility

Keyboard and touch friendly with 44px targets, visible focus,
`aria-live` results, fieldset/legend grouping, AA contrast in light and
dark, usable at 320px, and reduced-motion support.

## Limits

Scores architecture and control, not quality or price. It relies on
observable behavior and vendor statements; it cannot verify silent
telemetry or server-side retention. Local is not automatically private.

## Next tools

- `../skill-safety-checklist/` — Skill safety checklist
- `../free-tier-map/` — Free tier map
