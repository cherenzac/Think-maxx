# Free-Tier Map

public Think Best tool build — 2026-12-26 14:37 America/Los_Angeles.
Supersedes: nothing (first build). Changed: initial version.
Updated 2026-12-26 14:41 America/Los_Angeles: worked-example section added before the footer; no logic changed.

Status: PRIVATE. Not published. No GitHub writes were made. Identity gate and
owner review must pass before anything here goes public.

## What it is

A single-file tool (`index.html`, zero external assets) that maps six
generic, fictional free-tier archetypes — chat seat, API credits, GPU
notebook, app hosting, object/file storage, and vector database. Each card
lists limits to check, expiry traps, data-use questions, and the upgrade
trigger that usually ends the free ride. Cards filter by need (try ideas,
prototype, run a small app, store/search data, heavy compute). Selected
cards plus universal questions build a copyable plain-text checklist. A
cost-trap calculator multiplies users × requests per user × unit cost past
a free allowance, showing billable requests, monthly cost, free coverage,
the user count where free runs out, and the cost at 10× users.

## Honest limits

- Generic archetypes only: no vendor names, prices, claims, or availability.
- Real offers differ in every detail and change often; verify current terms
  yourself on the provider's own pages before relying on a free tier.
- The calculator is arithmetic on entered numbers; it knows nothing about
  tiers, minimums, taxes, egress, support plans, or overage rules.
- Education only — not financial, legal, or procurement advice.

## Checks

- Strict CSP meta tag, no external requests, no storage, no tracking, no upload.
- Keyboard and touch: native buttons/checkboxes/inputs, 44px targets,
  visible focus, aria-live status, aria-pressed toggles.
- Dark mode follows the OS, with a manual toggle; 320px layout holds.
- DOM built with `textContent` only; no markup injection surface.
- No personal information, no secrets, fictional/generic data only.
