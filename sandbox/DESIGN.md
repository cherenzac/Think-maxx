# ThinkMax design

Updated Dec 26, 2026. Supersedes the Dec 26 afternoon draft.
Changed: design playbook and 40 AI UI rules applied. The beach scene
stays vibrant as the one strong anchor. Everything else subtracts.

## Thesis

Workshop by the sea. One small working thing a day.
Cream paper, teak, deep teal, ocean, leaf green, hibiscus used sparingly.
Serif headlines, plain body text, visible text links for every destination.
The room scene is an entry point, never a puzzle. The menu and the list
below it reach everything the scene reaches.

## Rules

1. Say each thing once. Delete text the visitor can act without.
2. One term per concept, everywhere. Plain literal copy. No slogans as labels.
3. No eyebrow labels, no all-caps labels, no zero-padded numbering.
4. Buttons name the exact action: "Use this tool", "Copy link", "Browse 40 tools".
5. Subtract by default. Fewest borders possible. Never nest bordered boxes.
6. No colored left-border accents. Badges only for a real exception or status.
7. Color carries meaning. Solid hero color, one per category. Gradients live
   in the beach scene only. No glows, no pulsing dots, no decorative icons.
8. One clear path per view. One dominant element, one filled primary action.
9. Controls sit next to the thing they change. Sibling controls align and
   share size. Reserve space so nothing shifts while loading.
10. Predictable states. Full row clickable when it has one destination.
    Summary first. Cap long lists. Never nest modals.
11. Search and filter state lives in the URL hash, so views survive refresh
    and can be shared. Back and forward keep working.
12. One system, every page. Reuse components. Simple, not bland: the scene
    and the category color are the visual anchor.
13. Critique the screen before shipping. Delete more than feels necessary.

## Components

- Masthead: logo, name, plain nav links, current page marked.
- Hero: solid category color, title, one sentence, one primary action,
  one quiet "Copy link". No stat chips, no pill nav, no eyebrow.
- Cards and rows: one idea, one destination, plain border, no shadow.
- Forms: one label per field, instructions only where needed, errors say
  what happened and what to do next.
- Dialog: only to preview a room object. Esc closes, focus returns.
- Motion: short color transitions. Reduced motion stops nonessential motion.
- Dark mode follows the system. Contrast AA in both themes.

## Rules that do not change

Shipped projects only on the Projects page. Queued work stays private.
No personal details or secrets in content. Zero external assets.
Strict CSP. Https-only links. Honest limits on every tool.
Worked example on every tool. Keyboard and touch throughout.

## Single-file color rule

Each page inlines its CSS, so any single file opened alone renders in
full color. Never ship a page that depends on a stylesheet link for color.
