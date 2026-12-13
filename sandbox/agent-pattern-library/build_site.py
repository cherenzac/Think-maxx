#!/usr/bin/env python3
"""Generate the Agent Pattern Library static site from patterns.json.

Python 3 standard library only. No network, no external assets.

Usage:
    python3 build_site.py           Regenerate site/ from patterns.json.
    python3 build_site.py --check   Verify every internal link in site/.
    python3 build_site.py --help    Show this help.

Validation happens before any file is written, so a failed run leaves
the previous site/ untouched.
"""

import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "patterns.json"
SITE_DIR = ROOT / "site"

USAGE = """Usage:
  python3 build_site.py           Regenerate site/ from patterns.json.
  python3 build_site.py --check   Verify every internal link in site/.
  python3 build_site.py --help    Show this help (also -h).
"""

REQUIRED_TEXT_FIELDS = (
    "slug",
    "name",
    "summary",
    "when_to_use",
    "failure_mode",
    "tradeoff",
)
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

STYLE_CSS = """\
:root {
  color-scheme: light;
  --text: #1a2332;
  --muted: #46536a;
  --background: #ffffff;
  --surface: #f2f5f9;
  --border: #c3cedd;
  --link: #0b4f9e;
  --focus: #b3540a;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background: var(--background);
  color: var(--text);
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  font-size: 1rem;
  line-height: 1.55;
}

.wrap {
  width: 100%;
  max-width: 64rem;
  margin: 0 auto;
  padding: 0 1rem;
}

header {
  border-bottom: 0.125rem solid var(--border);
  background: var(--surface);
}

header .wrap {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 0.5rem 1.5rem;
  padding-top: 0.75rem;
  padding-bottom: 0.75rem;
}

.site-title {
  margin: 0;
  font-weight: 700;
  font-size: 1.125rem;
}

nav ul {
  display: flex;
  flex-wrap: wrap;
  gap: 0.25rem 1.25rem;
  margin: 0;
  padding: 0;
  list-style: none;
}

a {
  color: var(--link);
  text-decoration: underline;
  text-underline-offset: 0.15em;
}

a:hover {
  text-decoration-thickness: 0.15em;
}

a:focus-visible {
  outline: 0.2rem solid var(--focus);
  outline-offset: 0.15rem;
  border-radius: 0.125rem;
}

main {
  padding-top: 1.5rem;
  padding-bottom: 2.5rem;
}

h1 {
  margin: 0 0 0.75rem;
  font-size: 2rem;
  line-height: 1.2;
}

h2 {
  margin: 1.75rem 0 0.5rem;
  font-size: 1.35rem;
  line-height: 1.3;
}

h3 {
  margin: 0 0 0.4rem;
  font-size: 1.1rem;
  line-height: 1.35;
}

p {
  margin: 0 0 1rem;
}

.lede {
  font-size: 1.125rem;
  color: var(--muted);
}

.slug {
  color: var(--muted);
}

.slug code {
  font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  font-size: 0.95em;
}

.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 16rem), 1fr));
  gap: 1rem;
  margin: 0;
  padding: 0;
  list-style: none;
}

.card {
  border: 0.0625rem solid var(--border);
  border-radius: 0.5rem;
  background: var(--surface);
  padding: 1rem;
}

.card p {
  margin-bottom: 0.75rem;
}

ol.steps li {
  margin-bottom: 0.4rem;
}

.table-scroll {
  overflow-x: auto;
  border: 0.0625rem solid var(--border);
  border-radius: 0.5rem;
}

table {
  border-collapse: collapse;
  width: 100%;
  min-width: 36rem;
}

caption {
  padding: 0.75rem 1rem;
  text-align: left;
  font-weight: 700;
}

th,
td {
  padding: 0.65rem 0.85rem;
  border-top: 0.0625rem solid var(--border);
  text-align: left;
  vertical-align: top;
}

thead th {
  border-top: none;
  background: var(--surface);
}

tbody th {
  font-weight: 700;
}

.back-links {
  margin-top: 2rem;
  padding-top: 1rem;
  border-top: 0.0625rem solid var(--border);
}

footer {
  border-top: 0.125rem solid var(--border);
  background: var(--surface);
  color: var(--muted);
}

footer .wrap {
  padding-top: 1rem;
  padding-bottom: 1rem;
}

footer p {
  margin: 0;
}

@media (max-width: 40rem) {
  h1 {
    font-size: 1.6rem;
  }

  header .wrap {
    flex-direction: column;
    gap: 0.35rem;
  }
}
"""


class DataError(Exception):
    """Raised when patterns.json is missing or invalid."""


def esc(value):
    """HTML-escape a data value for text and attribute contexts."""
    return html.escape(str(value), quote=True)


def load_patterns():
    """Load and fully validate patterns.json. Raises DataError."""
    try:
        raw = DATA_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise DataError(f"error: {DATA_FILE.name} not found") from None
    except OSError as exc:
        raise DataError(f"error: could not read {DATA_FILE.name}: {exc}") from None

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise DataError(f"error: {DATA_FILE.name} is not valid JSON: {exc}") from None

    if not isinstance(data, list):
        raise DataError(
            f"error: {DATA_FILE.name} must contain a list of pattern objects"
        )
    if not data:
        raise DataError(
            f"error: {DATA_FILE.name} contains an empty pattern list; "
            "at least one pattern is required"
        )

    seen_slugs = set()
    for index, entry in enumerate(data):
        where = f"pattern #{index + 1}"
        if not isinstance(entry, dict):
            raise DataError(f"error: {where} must be an object")
        slug = entry.get("slug")
        if isinstance(slug, str) and slug.strip():
            where = f"pattern '{slug}'"
        for field in REQUIRED_TEXT_FIELDS:
            value = entry.get(field)
            if not isinstance(value, str) or not value.strip():
                raise DataError(
                    f"error: {where} has a missing or empty required "
                    f"field: {field}"
                )
        if not SLUG_RE.match(entry["slug"]):
            raise DataError(
                f"error: {where} has an invalid slug: {entry['slug']!r} "
                "(use lowercase letters, digits, and single hyphens)"
            )
        if entry["slug"] in seen_slugs:
            raise DataError(f"error: duplicate slug: {entry['slug']}")
        seen_slugs.add(entry["slug"])

        steps = entry.get("how_it_works")
        if (
            not isinstance(steps, list)
            or not 3 <= len(steps) <= 5
            or any(not isinstance(s, str) or not s.strip() for s in steps)
        ):
            raise DataError(
                f"error: {where} has a missing or invalid required "
                "field: how_it_works (a list of 3 to 5 non-empty steps)"
            )
    return data


def page_shell(title, prefix, body):
    """Wrap page body HTML in the shared accessible page shell.

    prefix is "" for pages in site/ and "../" for site/patterns/.
    """
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src data:; base-uri 'none'; form-action 'none'">
<title>{esc(title)} | Agent Pattern Library</title>
<link rel="stylesheet" href="{prefix}style.css">
</head>
<body>
<header>
<div class="wrap">
<p class="site-title">Agent Pattern Library</p>
<nav aria-label="Site">
<ul>
<li><a href="{prefix}index.html">Pattern library home</a></li>
<li><a href="{prefix}compare.html">Compare all patterns</a></li>
</ul>
</nav>
</div>
</header>
<main>
<div class="wrap">
{body}
</div>
</main>
<footer>
<div class="wrap">
<p>Agent Pattern Library: a static reference generated from patterns.json. No JavaScript required.</p>
</div>
</footer>
</body>
</html>
"""


def render_index(patterns):
    cards = []
    for pattern in patterns:
        cards.append(
            '<li class="card">\n'
            f"<h3>{esc(pattern['name'])}</h3>\n"
            f"<p>{esc(pattern['summary'])}</p>\n"
            f'<p><a href="patterns/{esc(pattern["slug"])}.html">'
            f"Read about the {esc(pattern['name'])} pattern</a></p>\n"
            "</li>"
        )
    cards_html = "\n".join(cards)
    body = f"""<h1>Agent Pattern Library</h1>
<p class="lede">A small field guide to six reusable patterns for designing AI agents: what each one is, when to use it, how it works, how it fails, and what it costs.</p>
<p>Start with a pattern below, or see them side by side in the <a href="compare.html">comparison table of all six patterns</a>.</p>
<h2>Patterns</h2>
<ul class="cards">
{cards_html}
</ul>"""
    return page_shell("Home", "", body)


def render_pattern(pattern):
    steps = "\n".join(
        f"<li>{esc(step)}</li>" for step in pattern["how_it_works"]
    )
    body = f"""<h1>{esc(pattern['name'])}</h1>
<p class="lede">{esc(pattern['summary'])}</p>
<p class="slug">Pattern slug: <code>{esc(pattern['slug'])}</code></p>
<h2>When to use it</h2>
<p>{esc(pattern['when_to_use'])}</p>
<h2>How it works</h2>
<ol class="steps">
{steps}
</ol>
<h2>Failure mode</h2>
<p>{esc(pattern['failure_mode'])}</p>
<h2>Tradeoff</h2>
<p>{esc(pattern['tradeoff'])}</p>
<p class="back-links"><a href="../index.html">Back to the pattern library home page</a> or <a href="../compare.html">compare all patterns in one table</a>.</p>"""
    return page_shell(pattern["name"], "../", body)


def render_compare(patterns):
    rows = []
    for pattern in patterns:
        rows.append(
            "<tr>\n"
            f'<th scope="row"><a href="patterns/{esc(pattern["slug"])}.html">'
            f"{esc(pattern['name'])}</a></th>\n"
            f"<td>{esc(pattern['when_to_use'])}</td>\n"
            f"<td>{esc(pattern['failure_mode'])}</td>\n"
            f"<td>{esc(pattern['tradeoff'])}</td>\n"
            "</tr>"
        )
    rows_html = "\n".join(rows)
    body = f"""<h1>Compare all patterns</h1>
<p class="lede">The six agent patterns side by side: when each one fits, how each one fails, and what each one costs.</p>
<div class="table-scroll">
<table>
<caption>Comparison of the six agent patterns</caption>
<thead>
<tr>
<th scope="col">Pattern</th>
<th scope="col">When to use</th>
<th scope="col">Failure mode</th>
<th scope="col">Tradeoff</th>
</tr>
</thead>
<tbody>
{rows_html}
</tbody>
</table>
</div>
<p class="back-links"><a href="index.html">Back to the pattern library home page</a></p>"""
    return page_shell("Compare all patterns", "", body)


def render_site(patterns):
    """Render every output file in memory: {relative path: content}."""
    files = {
        Path("index.html"): render_index(patterns),
        Path("compare.html"): render_compare(patterns),
        Path("style.css"): STYLE_CSS,
    }
    for pattern in patterns:
        files[Path("patterns") / f"{pattern['slug']}.html"] = render_pattern(
            pattern
        )
    return files


def build():
    try:
        patterns = load_patterns()
    except DataError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    # Render everything before writing anything, so a failure above
    # leaves the previous site/ untouched.
    files = render_site(patterns)

    (SITE_DIR / "patterns").mkdir(parents=True, exist_ok=True)
    for relative_path, content in files.items():
        (SITE_DIR / relative_path).write_text(content, encoding="utf-8")

    # Remove stale generated pages (for example after a pattern is
    # renamed or removed) so the site always matches patterns.json.
    expected = {SITE_DIR / relative_path for relative_path in files}
    for existing in list(SITE_DIR.glob("*.html")) + list(
        (SITE_DIR / "patterns").glob("*.html")
    ):
        if existing not in expected:
            existing.unlink()

    print(f"Built {len(patterns)} pattern pages in site/")
    return 0


class LinkCollector(HTMLParser):
    """Collect href/src attribute values from an HTML page."""

    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for attr, value in attrs:
            if attr in ("href", "src") and value:
                self.links.append(value)


def check():
    if not SITE_DIR.is_dir():
        print(
            "error: site/ does not exist; run python3 build_site.py first",
            file=sys.stderr,
        )
        return 1
    pages = sorted(SITE_DIR.rglob("*.html"))
    if not pages:
        print("error: no HTML pages found in site/", file=sys.stderr)
        return 1

    site_root = SITE_DIR.resolve()
    broken = []
    checked = 0
    for page in pages:
        collector = LinkCollector()
        collector.feed(page.read_text(encoding="utf-8"))
        for link in collector.links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                continue  # external link, not an internal file
            target_path = unquote(parts.path)
            if not target_path:
                continue  # fragment-only link within the same page
            checked += 1
            target = (page.parent / target_path).resolve()
            inside_site = target == site_root or site_root in target.parents
            if not inside_site or not target.is_file():
                broken.append(
                    f"{page.relative_to(SITE_DIR)} -> {link}"
                )

    if broken:
        for item in broken:
            print(f"error: broken internal link: {item}", file=sys.stderr)
        return 1
    print(
        f"Checked {checked} internal links in {len(pages)} pages: "
        "all resolve."
    )
    return 0


def main(argv):
    if argv in (["-h"], ["--help"]):
        print(USAGE, end="")
        return 0
    if argv == ["--check"]:
        return check()
    if argv == []:
        return build()
    print(USAGE, end="", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
