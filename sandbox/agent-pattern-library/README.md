# Agent Pattern Library

A multi-page static website explaining six common AI agent patterns:
planner-executor, reviewer gate, retry with feedback, tool-use loop,
memory and retrieval, and eval loop. Each pattern gets its own page, and
a comparison page puts all six side by side.

The site is generated from a small JSON data file by a Python 3
standard-library script. There are no build dependencies, no external
assets, fonts, or scripts, and no network calls. The generated site works
opened directly from disk with JavaScript disabled.

## Open the site

Open `site/index.html` in any web browser. From there, follow the card
links to each pattern page, or open the comparison table. No server is
needed.

## Regenerate the site

From this folder (`sandbox/agent-pattern-library/`):

```sh
python3 build_site.py
```

This reads `patterns.json`, validates it, and rewrites `site/`. On
success it prints a summary line naming the pattern count (for example
`Built 6 pattern pages in site/`) and exits 0. Output is deterministic:
running it twice in a row produces byte-identical files.

Validation happens before any file is written, so a failed run leaves the
previous `site/` untouched. Missing or malformed `patterns.json`, an
empty pattern list, a duplicate `slug`, or a missing/empty required field
prints an error to stderr naming the slug or field and exits 1. All text
from `patterns.json` is HTML-escaped in the output, so a summary
containing `<script>` renders as visible text, never as markup.

To verify that every internal link in the generated HTML resolves to an
existing file in `site/`:

```sh
python3 build_site.py --check
```

This prints the result to stdout and exits 0 on success. On failure it
exits 1 and names each broken link on stderr.

`python3 build_site.py --help` (or `-h`) prints usage to stdout and exits
0. Unknown arguments print usage to stderr and exit 1.

## patterns.json schema

`patterns.json` is a JSON list of pattern objects, one per pattern, in
the order they appear on the home page and in the comparison table. Each
object has these fields:

| Field          | Type             | Meaning                                            |
| -------------- | ---------------- | -------------------------------------------------- |
| `slug`         | string           | Unique URL-safe id (lowercase letters, digits, single hyphens). Becomes `site/patterns/<slug>.html`. |
| `name`         | string           | Display name, for example `Planner-Executor`.      |
| `summary`      | string           | One-line summary shown on the home-page card and at the top of the pattern page. |
| `when_to_use`  | string           | When this pattern is the right choice.             |
| `how_it_works` | list of 3-5 strings | The steps of the pattern, in order.             |
| `failure_mode` | string           | The characteristic way this pattern goes wrong.    |
| `tradeoff`     | string           | Cost and latency note: what the pattern buys and what it charges. |

All fields are required and must be non-empty. Slugs must be unique. To
add or edit a pattern, change `patterns.json` and rerun
`python3 build_site.py`; stale generated pages are removed automatically.

## File map

```text
agent-pattern-library/
  README.md                  This file.
  build_site.py              Generator and link checker (Python 3 stdlib).
  patterns.json              Source data: the six patterns.
  site/                      Generated site, committed alongside the source.
    index.html               Home page with one card per pattern.
    compare.html             Comparison table, one row per pattern.
    style.css                Stylesheet (written by the generator).
    patterns/
      planner-executor.html
      reviewer-gate.html
      retry-with-feedback.html
      tool-use-loop.html
      memory-and-retrieval.html
      eval-loop.html
```

That is 8 HTML files total: the home page, the comparison page, and one
page per pattern.

## Accessibility and mobile

Every page has `<html lang="en">`, a viewport meta tag, exactly one
`<h1>`, headings in order, and semantic `header` / `nav` / `main` /
`footer` landmarks. Link text describes its destination. Keyboard focus
is visible via a `:focus-visible` outline, and meaning is never carried
by color alone. The layout is fluid with a maximum content width, stays
readable at 360px wide with no horizontal scrolling, and the comparison
table scrolls within its own container on narrow screens. There is no
animation.

## Tests

Run these from `sandbox/agent-pattern-library/`:

1. Regeneration and determinism: `python3 build_site.py` exits 0 and its
   stdout names 6 patterns. Run it again and confirm no file changes
   (compare hashes, or `diff -r` against a copy of `site/` taken after
   the first run).
2. Link check: `python3 build_site.py --check` exits 0.
3. Page count: `find site -name '*.html' | wc -l` prints `8`.
4. No external references or scripts:
   `grep -R -E 'https?://|<script' site/` finds nothing.
5. Error handling: in a scratch copy under `/tmp`, corrupt
   `patterns.json` (malformed JSON, then a duplicate slug, then an empty
   list). Each run exits 1 with the error on stderr and `site/`
   unchanged.
6. Escaping: in the scratch copy, put `<script>alert(1)</script>` in a
   summary, rebuild, and confirm the generated page contains the escaped
   text (`&lt;script&gt;`) and no live script tag.
7. Accessibility and mobile: statically check the CSS and page
   structure against the "Accessibility and mobile" section above
   (viewport meta, one `<h1>` per page, landmarks, `:focus-visible`,
   fluid widths, table scroll container).
