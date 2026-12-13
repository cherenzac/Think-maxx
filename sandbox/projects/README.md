# ThinkMax Projects

The common website for the whole ThinkMax list. One self-contained page
shows every sandbox project — live and queued — scored on four axes and
ranked by a combined score, so the strongest next build is easy to spot
and shipped work is easy to find.

The page has no external assets, fonts, scripts, or network calls. All
styling and logic are inline in `index.html`, and all project data lives
in one JavaScript array in that file. Connector-shaped ideas in the list
use mock or simulated data only; nothing here reads a real account.

## Open it

Open `index.html` in any web browser, straight from disk. No server, no
build step, no dependencies. JavaScript must be on: the page renders and
ranks the list from its data (with JavaScript off it shows a short note
instead of a broken list).

On the page:

- Every project shows its global rank (`#1`, `#2`, ...), name, type,
  one-line summary, a **Live** or **Queued** label in words (never color
  alone), all four axis scores, and its combined score out of 20.
- Live projects link to the project itself with a relative path where
  that makes sense (for example `../retry-lab/index.html`), and to their
  commit at `https://github.com/cherenzac/Think-maxx/commit/<sha>`,
  shown as the short 7-character SHA.
- This page lists itself as live with the note "this page" instead of a
  commit link, because its own commit cannot exist inside its first
  commit. A later update can fill in that SHA (see "Nightly re-rank").
- The **All / Live / Queued** buttons filter the list. They are real
  buttons, reachable and operable by keyboard, with `aria-pressed`
  marking the active filter. Rank numbers are global: filtering never
  renumbers them, so a queued project that is `#1` overall still shows
  `#1` in the Queued view.

## The four scoring axes

Each axis is an integer from 1 to 5. Scores are opinions, meant to be
revisited as projects ship and tastes change.

| Axis | 1 means | 5 means |
| --- | --- | --- |
| Complexity | A tiny script or one simple screen; one idea, no moving parts | Many moving parts: state, seeded randomness, multiple views, tricky edge cases |
| Fun | Dry and purely functional; nobody plays with it twice | Hard to put down; people replay it or show it to someone |
| Effort | Quick to build well in one small sitting | A big build: lots of code, data, or polish before it is presentable |
| Usefulness | A curiosity; nice once, never needed again | Something people reach for again, or that teaches a reusable idea clearly |

Effort is the odd one out: a higher effort score makes a project *less*
attractive to build next, so it is inverted in the combined score.

## Combined score and ranking

```text
combined = fun + usefulness + complexity + (6 - effort)
```

The maximum is 20 (fun 5 + usefulness 5 + complexity 5 + (6 - effort 1)).
The minimum is 4. The `(6 - effort)` term flips effort so that a quick
build (effort 1) contributes 5 points and a heavy build (effort 5)
contributes 1.

Projects sort by combined score, highest first. Ties break in this
order:

1. Usefulness, highest first.
2. Fun, highest first.
3. Name, A to Z.

The sort is done by the page at load time from the data, so the order in
the data array does not matter.

## Data schema

All data is the `const PROJECTS = [...]` array in `index.html`. Each
entry is a plain object with exactly these fields:

| Field | Type | Meaning |
| --- | --- | --- |
| `slug` | string | Unique folder-style id, e.g. `"retry-lab"`. Matches the `sandbox/<slug>/` folder once built. |
| `name` | string | Display name, e.g. `"Retry Lab"`. Used for the A-Z tie-break. |
| `summary` | string | One or two plain sentences. Connector-shaped ideas must say mock/simulated here. Generic and fictional only: no real names, locations, or account data. |
| `type` | string | Short format label, e.g. `"Game (web)"`, `"Tool (CLI)"`, `"Website / explainer"`. |
| `status` | string | `"live"` once committed, `"queued"` before that. Nothing else. |
| `commit` | string | Full 40-character commit SHA for live projects, or `""` when there is none yet (queued projects, and this page in its first commit). The page builds the commit link from this value and handles `""` gracefully. |
| `path` | string | Relative link to the live project from `sandbox/projects/`, e.g. `"../retry-lab/index.html"` or `"../csv-to-markdown/README.md"` for a CLI. `""` when a link makes no sense (queued projects, this page). |
| `scores` | object | `{ "complexity": n, "fun": n, "effort": n, "usefulness": n }`, each an integer 1-5. |

Entries are written in JSON style (double-quoted keys and strings) so
tooling can extract and parse the array without running the page.

## Nightly re-rank: edit data only

The page is built so a nightly run never touches layout or logic. To
update the ranking, edit only the `PROJECTS` array in `index.html`:

1. **A queued project ships:** flip its `status` from `"queued"` to
   `"live"`, set `commit` to the full SHA of its commit, and set `path`
   to its relative link (for example `"../context-window-quest/README.md"`
   for a terminal game, or `"../<slug>/index.html"` for a web project).
2. **Scores change:** edit the four integers in `scores`. Be
   discriminating; if everything is a 5, the ranking says nothing.
3. **A new idea joins the queue:** append a new entry with
   `status: "queued"`, `commit: ""`, `path: ""`, and honest scores.
   Position in the array does not matter.
4. **This page's own commit lands:** set the `projects` entry's `commit`
   to that SHA so it gets a normal commit link like everything else.

Then reload the page. It re-sorts, re-ranks, recounts live/queued, and
the filters follow the new statuses with no further changes. Run the
checks below before committing an update.

## Local test approach (offline)

Run everything from this folder (`sandbox/projects/`). No network is
needed or used.

### 1. Data, sort order, and combined math (Node)

This extracts `PROJECTS` from `index.html`, validates the schema, and
prints the ranking. It exits 0 and prints `PASS` when everything holds;
any failed assertion exits non-zero with the reason.

```sh
node <<'NODE'
const fs = require("fs");
const assert = require("assert");

const html = fs.readFileSync("index.html", "utf8");
const match = html.match(/const PROJECTS = (\[[\s\S]*?\n\]);/);
assert(match, "PROJECTS array not found");
const PROJECTS = JSON.parse(match[1]);

assert.strictEqual(PROJECTS.length, 26, "expected 26 projects");
const live = PROJECTS.filter((p) => p.status === "live");
const queued = PROJECTS.filter((p) => p.status === "queued");
assert.strictEqual(live.length, 10, "expected 10 live");
assert.strictEqual(queued.length, 16, "expected 16 queued");
const withCommit = PROJECTS.filter((p) => p.commit !== "");
assert.strictEqual(withCommit.length, 9, "expected 9 commit links");

const slugs = new Set();
for (const p of PROJECTS) {
  assert(!slugs.has(p.slug), "duplicate slug: " + p.slug);
  slugs.add(p.slug);
  assert(p.name && p.summary && p.type, "missing text field: " + p.slug);
  assert(p.status === "live" || p.status === "queued", "bad status: " + p.slug);
  for (const axis of ["complexity", "fun", "effort", "usefulness"]) {
    const v = p.scores[axis];
    assert(Number.isInteger(v) && v >= 1 && v <= 5,
      "score out of range: " + p.slug + " " + axis + "=" + v);
  }
  if (p.commit !== "") {
    assert(/^[0-9a-f]{40}$/.test(p.commit), "bad commit SHA: " + p.slug);
    assert.strictEqual(p.status, "live", "queued project has a commit: " + p.slug);
  }
  if (p.status === "queued") {
    assert.strictEqual(p.commit, "", "queued commit must be empty: " + p.slug);
    assert.strictEqual(p.path, "", "queued path must be empty: " + p.slug);
  }
  if (p.path !== "") {
    assert(!/^(https?:)?\/\//.test(p.path), "path must be relative: " + p.slug);
  }
}

const combined = (p) =>
  p.scores.fun + p.scores.usefulness + p.scores.complexity + (6 - p.scores.effort);

const ranked = [...PROJECTS].sort((a, b) =>
  combined(b) - combined(a) ||
  b.scores.usefulness - a.scores.usefulness ||
  b.scores.fun - a.scores.fun ||
  a.name.localeCompare(b.name));

ranked.forEach((p, i) => {
  const c = combined(p);
  assert(c >= 4 && c <= 20, "combined out of range: " + p.slug);
  console.log("#" + (i + 1) + " " + p.slug + " [" + p.status + "] combined " + c + "/20");
  if (i > 0) {
    assert(combined(ranked[i - 1]) >= c, "sort order broken at #" + (i + 1));
  }
});

console.log("PASS: 26 projects, 10 live, 16 queued, 9 commit links, scores in range, sort order valid");
NODE
```

Expected: the ranked list `#1` to `#26`, then the `PASS` line. Compare
the top of the list against the rendered page; they must match exactly,
including tie-breaks.

### 2. No external assets; commit links well-formed

```sh
# The only https URL in the file is the commit-link base:
grep -o 'https://[^" ]*' index.html | sort -u
# Expected, exactly one line:
# https://github.com/cherenzac/Think-maxx/commit/

# No external scripts, stylesheets, fonts, or images:
grep -nE '<(script|link|img)[^>]+(src|href)=' index.html || echo "no external assets"
# Expected: no external assets

# Exactly one h1, and a viewport meta tag:
grep -c '<h1>' index.html
grep -c 'name="viewport"' index.html
# Expected: 1 and 1
```

### 3. Render check (manual, from disk)

1. Open `index.html` in a browser from disk (no server). The header
   counts read "26 projects: 10 live, 16 queued" and 26 cards render,
   ranked `#1` to `#26`, matching the Node output above.
2. Click **Live**: 10 cards, each labeled Live; 9 carry a 7-character
   commit link, and this page reads "Live — this page". Click
   **Queued**: 16 cards labeled Queued, keeping their global rank
   numbers. Click **All** to restore.
3. Keyboard only: Tab reaches the three filter buttons and every link
   with a visible focus outline; Enter or Space activates a focused
   filter button.
4. Narrow the window to phone width (about 360px): cards stack in one
   column with no horizontal scrolling and no clipped text.
5. Spot-check one combined score by hand from the four axis scores on
   its card using the formula above.

## Files

- `index.html` — the whole page: markup, inline styles, the `PROJECTS`
  data array, and the ranking/rendering script.
- `README.md` — this file.
