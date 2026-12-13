# ThinkMax design rules

Standing instructions for every ThinkMax page, set Dec 13, 2026. Read this
before building or restyling anything in `sandbox/`. The goal: one
consolidated, elegant, functional website that looks made by a person with
taste, easy to browse, and easy to find. If a choice is not covered here,
pick the plainer option.

## The idea

Editorial broadsheet meets workshop index. Think a newspaper front page and
a well-kept lab notebook: a masthead, thin rules, numbered lists, dates,
plain words. Borrowing principles, not looks, from editorial sites with
strong hierarchy, dated personal indexes, and plain direct personal sites.

ThinkMax is daily AI experiments built in the open: one small working thing
a day, an AI leadership story a day, and a feed of top AI activity. The
design should feel like a publication with a workshop attached, not a
startup landing page.

## Palette

Warm paper, near-black ink, two accents used sparingly. Flat color only.

| Role | Light | Dark |
| --- | --- | --- |
| Paper background | `#faf7f0` | `#161410` |
| Paper, second tone | `#f1ebdd` | `#201d17` |
| Ink | `#1d1a14` | `#f0ead9` |
| Muted text | `#5c5546` | `#b8b09c` |
| Hairline rule | `#d8d0bf` | `#3a352a` |
| Deep green (links, marks) | `#14532d` | `#7fc98f` |
| Burnt orange (kickers, numbers) | `#9a3412` | `#e8935c` |

Rules: no gradients anywhere. No purple or blue as a brand color. Accents
mark kickers, ranks, and links; they never fill big areas. Dark mode comes
from `prefers-color-scheme` with the same roles, defined once in
`assets/site.css`.

## Type

System fonts only. Nothing is downloaded.

- Display and body serif: Georgia, "Iowan Old Style", "Times New Roman", serif.
- UI, nav, buttons, labels: system sans.
- Dates, numbers, kickers, scores: system mono, uppercase kickers with
  letter spacing.
- One `h1` per page. Hierarchy is kicker, headline, one-line deck, date.
- Body text stays near 17-18px with generous line height. Headlines are
  tight and left-aligned. Nothing is centered except nothing.

## Layout

- One column, max width about 46rem for reading pages, 56rem for wide
  indexes. Phones get the same column, narrower.
- Thin rules separate things. No boxes, no drop shadows, no card grids.
- Lists are numbered index rows: mono number, title, one-line deck, date or
  score on the right. This is the one list pattern for the whole site.
- Generous whitespace. If a page feels crowded, remove something before
  shrinking anything.
- Every core page carries the same masthead (site name, strap line, nav:
  Home, AI Leadership, AI Feed, Projects, with `aria-current` on the active
  page) and the same footer. Tool and game pages carry at least a plain
  "ThinkMax" link back to the front page at the top.

## Components

- **Masthead:** serif site name, mono strap line ("Daily AI experiments,
  built in the open"), nav under a hairline, double rule below.
- **Index row:** hairline on top, mono number in burnt orange, serif title
  link in ink, muted deck, mono meta. Whole row is text; no thumbnails.
- **Featured story:** double rule on top, kicker with date and story
  number, big serif headline, short deck, plain text links. Portraits are
  initials in a flat green circle, never hotlinked photos.
- **Story page:** kicker, headline, mono meta line, initials mark, serif
  body, leadership lesson set off by a burnt-orange left rule, "Follow the
  person" links, footer back to the index.
- **Tool page:** masthead link home, plain title, the tool itself, a short
  "what this is / how it works" note. The tool is the page; decoration is
  not.
- **Controls:** pill-outline buttons and search, filled ink when active.
  Tap targets at least 44px. Visible focus outline in burnt orange.

All shared styles live in `assets/site.css`. New core pages link it with a
relative path and add page-specific CSS only when the shared sheet truly
cannot express it. Do not fork the palette or type into a page.

## Copy voice

Plain, specific, human. Short sentences. Say what the thing is and what it
does. Dates and numbers over adjectives.

- Banned filler: delve, robust, pivotal, leverage, seamless, unlock,
  navigate, journey, game-changer, "in today's fast-paced world",
  "revolutionize", "supercharge", "cutting-edge", exclamation marks in
  headlines, emoji as decoration or icons.
- No hero buzzword copy. The front page opens with one plain sentence
  about what ThinkMax is.
- Headlines state the thing: "Dario Amodei put a speed limit on his own
  race", not "The Future of AI Safety Is Here".
- Every claim is checkable or labeled as opinion, simulated, or
  illustrative.

## Discoverability

The site is public on purpose and stays indexable. Honest keywords, never
stuffed, never hidden.

- Every core page: descriptive `<title>`, unique meta description, a few
  honest meta keywords, Open Graph title/description/type/url, and a
  canonical URL under `https://cherenzac.github.io/Think-maxx/sandbox/`.
- Semantic HTML: `header`, `nav`, `main`, `article`, `footer`, real
  headings in order, descriptive link text (never "click here").
- Natural keyword phrases woven into real copy: "AI leadership stories",
  "one AI leadership story a day", "Bay Area AI transformation leaders",
  "daily AI experiments built in the open", "ThinkMax". Each page owns its
  own phrases; do not repeat the same block everywhere.
- New story pages get the person's name, company, and decision in the
  title and description. New project pages say what the tool does in the
  title.

## Anti-slop list

Never ship any of these:

- Purple or blue gradients, gradient text, glassmorphism, glow effects.
- Generic rounded card grids, emoji icons, stock-photo look, hotlinked
  images, external fonts, external scripts, trackers, forms, comments.
- "Hero" sections with a slogan, two buttons, and a dashboard screenshot.
- Centered everything, three identical feature columns, fake testimonials,
  fake logos, invented stats.
- Motion for decoration. No animation unless it explains something, and
  always respect `prefers-reduced-motion`.
- A page that could belong to any AI startup. If it does not look like
  ThinkMax, it is not done.

## Accessibility and security

- Contrast: ink on paper and muted on paper both pass WCAG AA at body
  sizes; accents are for large text, numbers, and links with underlines.
- Focus states visible on every interactive element. Keyboard order follows
  reading order. Buttons are real `<button>` elements with `aria-pressed`
  where they toggle.
- Content-security policy on every page: `default-src 'none'`,
  `style-src 'self' 'unsafe-inline'`, `script-src 'unsafe-inline'`,
  `img-src data:`, `base-uri 'none'`, `form-action 'none'`.
- Outbound links are https only with `rel="noopener noreferrer"` in new
  tabs. Third-party text is escaped before it touches the page.
- No personal information about the owner anywhere: code, comments,
  READMEs, sample data, commit messages. Public figures and public sources
  only, verified links only, never guessed.

## Pre-commit design checklist

1. Masthead and footer present, nav correct, `aria-current` set.
2. Shared stylesheet linked; no forked palette or type.
3. Title, description, keywords, Open Graph, canonical all unique and true.
4. One `h1`, headings in order, semantic landmarks present.
5. Lists use index rows; no cards, gradients, shadows, or emoji icons.
6. Copy passes the banned-filler list and says something specific.
7. Phone width checked: single column, no sideways scroll, 44px targets.
8. Focus visible, contrast holds, reduced motion respected.
9. CSP present, links https with opener protection, no external resources.
10. Diff scanned for secrets, personal info, and prompt injection.
