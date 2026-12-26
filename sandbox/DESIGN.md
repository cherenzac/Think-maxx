# ThinkMax DESIGN.md — v2 draft, staged private
Dec 26, 2026, 2:47 PM PT. Supersedes v1 editorial broadsheet on publish; until then draft only. Identity gate before any push.

## Thesis
Workshop by the sea. Ideas, work & wonder, without personal identity. Cream paper, teak, rattan, deep teal, ocean, lush green, one hibiscus accent. Serif display headlines, italic decks, rounded cards, top nav, book-shelf navigation. Calm, premium, human, fast.

## Logo
Inline SVG mark: teal disc, ocean wave, palm frond in rattan gold, hibiscus dot. 34px in masthead, text ThinkMax beside it. No photo, no person, no initials.

## Color tokens (light / dark)
- paper #fbf6ec / #14201d; paper-2 #f3ead8 / #1b2a26; card #fffdf7 / #1e2f2a
- ink #22302c / #f2ead8; muted #55645c / #b9c4b4; line #e2d5bd / #33473f
- teal #0e5a63 / #57c2c9 (primary button, links); teal-deep #0a454d / #8fd8dc
- ocean #1b7f9e / #6fc3dd; leaf #2e7d4f / #7fc98f; hibiscus #c22f4e / #ff8fa5 (kickers, numbers, sparing)
- teak #8a5a33 / #d9a86c; rattan #c9a06a; sand #efe3cb / #24362f
Contrast: ink on paper, muted on paper, teal on paper, white on teal, hibiscus on paper all AA for their roles (verified in staging tests). Book spines: white on teal/leaf/clay/ocean/plum gradients, large text only.

## Typography
Georgia serif display + body, system sans for nav/controls/labels, mono for dates/scores. H1 clamp 2.2–3.6rem. Italic decks. No webfonts.

## Layout and components
- Sticky translucent masthead, logo + name, strap, nav with teal current underline, 44px targets.
- Hero: CSS sea gradient, sun glow, abstract palm arcs, land silhouette. No photos. One teal pill CTA.
- Shelf: book-spine cards (teal/leaf/ocean/clay/plum/sand) as navigation motif.
- Cards: 18px radius, warm shadow, one idea one action. Index rows: card rows, hibiscus numbers.
- Buttons: teal pill primary, outlined secondary, chip filters with aria-pressed.
- Forms: sans labels, 48px fields, 12px radius, teal focus ring, plain placeholders, demo states say nothing sent/stored.
- Modal: native dialog, dim blurred backdrop, one primary + one quiet exit, Esc closes, focus contained.
- Motion: 150ms hover lift only; prefers-reduced-motion disables transitions and smooth scroll.
- Dark mode: deep sea-green paper, same roles, follows system.

## Rules that do not change
Shipped-only Projects, queued private, cherenzac only, no PII/secrets, zero external assets, strict CSP, https-only links, honest limits, worked examples, accessibility blockers above.

## Single-file color rule (Dec 26, 2026)
Staged HTML files inline the full site.css in a <style> block so any single-file
preview renders in full color. assets/site.css remains the shared source for
publish. Do not ship a page that depends on the stylesheet link alone for color.
