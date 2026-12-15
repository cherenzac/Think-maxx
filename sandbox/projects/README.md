# ThinkMax Projects

The common website for the shipped ThinkMax list. One self-contained page
shows every published sandbox project, scored on four axes and ranked by a
combined score, so shipped work is easy to find and compare.

Only finished, published work appears here. Unshipped work is not named or
listed on this page; it joins the list only after its commit is verified
live, with its real SHA.

The page links the shared stylesheet at `../assets/site.css`. It has no
external assets, fonts, scripts, or network calls, and all project data
lives in one JavaScript array in `index.html`. Connector-shaped projects
in the list use mock or simulated data only; nothing here reads a real
account.

## Open it

Open `index.html` in any web browser, straight from disk. No server, no
build step, no dependencies. JavaScript must be on: the page renders and
ranks the list from its data (with JavaScript off it shows a short note
instead of a broken list).

On the page:

- Every project shows its rank (`#1`, `#2`, ...), name, type, one-line
  summary, a **Live** label in words (never color alone), all four axis
  scores, and its combined score out of 20.
- Each project links to the project itself with a relative path where
  that makes sense (for example `../retry-lab/index.html`), and to its
  commit at `https://github.com/cherenzac/Think-maxx/commit/<sha>`,
  shown as the short 7-character SHA.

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
attractive, so it is inverted in the combined score.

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
| `slug` | string | Unique folder-style id, e.g. `"retry-lab"`. Matches the `sandbox/<slug>/` folder. |
| `name` | string | Display name, e.g. `"Retry Lab"`. Used for the A-Z tie-break. |
| `summary` | string | One or two plain sentences. Connector-shaped projects must say mock/simulated here. Generic and fictional only: no real names, locations, or account data. |
| `type` | string | Short format label, e.g. `"Game (web)"`, `"Tool (CLI)"`, `"Website / explainer"`. |
| `status` | string | Always `"live"`. Only shipped projects are listed. |
| `commit` | string | Full 40-character commit SHA of the verified live commit. |
| `path` | string | Relative link to the live project from `sandbox/projects/`, e.g. `"../retry-lab/index.html"` or `"../csv-to-markdown/README.md"` for a CLI. `""` when a link makes no sense (this page). |
| `scores` | object | `{ "complexity": n, "fun": n, "effort": n, "usefulness": n }`, each an integer 1-5. |

Entries are written in JSON style (double-quoted keys and strings) so
tooling can extract and parse the array without running the page.

## Nightly re-rank: edit data only

The page is built so a nightly run never touches layout or logic. To
update the ranking, edit only the `PROJECTS` array in `index.html`:

1. **A project ships and its commit is verified live:** append its entry
   with `status: "live"`, the full verified SHA in `commit`, and its
   relative `path`. Never add an entry before that verification, and
   never name unshipped work here.
2. **Scores change:** edit the four integers in `scores`. Be
   discriminating; if everything is a 5, the ranking says nothing.

Then reload the page. It re-sorts, re-ranks, and recounts with no
further changes. Run the checks below before committing an update.

## Local test approach (offline)

Run everything from this folder (`sandbox/projects/`). No network is
needed or used.

### 1. Data, sort order, and combined math (Node)

This extracts `PROJECTS` from `index.html`, validates the schema, and
prints the ranking. It exits 0 and prints `PASS` when everything holds;
any failed assertion exits non-zero with the reason. Update the expected
counts when a new shipped project joins the list.

```sh
node <<'NODE'
const fs = require("fs");
const assert = require("assert");

const html = fs.readFileSync("index.html", "utf8");
const match = html.match(/const PROJECTS = (\[[\s\S]*?\n\]);/);
assert(match, "PROJECTS array not found");
const PROJECTS = JSON.parse(match[1]);

assert.strictEqual(PROJECTS.length, 10, "expected 10 shipped projects");
assert(PROJECTS.every((p) => p.status === "live"), "every entry must be live");
assert(PROJECTS.every((p) => /^[0-9a-f]{40}$/.test(p.commit)),
  "every entry needs a verified commit SHA");

const slugs = new Set();
for (const p of PROJECTS) {
  assert(!slugs.has(p.slug), "duplicate slug: " + p.slug);
  slugs.add(p.slug);
  assert(p.name && p.summary && p.type, "missing text field: " + p.slug);
  for (const axis of ["complexity", "fun", "effort", "usefulness"]) {
    const v = p.scores[axis];
    assert(Number.isInteger(v) && v >= 1 && v <= 5,
      "score out of range: " + p.slug + " " + axis + "=" + v);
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
  console.log("#" + (i + 1) + " " + p.slug + " combined " + c + "/20");
  if (i > 0) {
    assert(combined(ranked[i - 1]) >= c, "sort order broken at #" + (i + 1));
  }
});

console.log("PASS: 10 shipped projects, all live with commit SHAs, scores in range, sort order valid");
NODE
```

Expected: the ranked list `#1` to `#10`, then the `PASS` line. Compare
the top of the list against the rendered page; they must match exactly,
including tie-breaks.

### 2. No external assets; commit links well-formed

```sh
# Exactly one h1, a viewport meta tag, and the CSP meta tag:
grep -c '<h1>' index.html
grep -c 'name="viewport"' index.html
grep -c 'Content-Security-Policy' index.html
# Expected: 1, 1, and 1
```

### 3. Render check (manual, from disk)

1. Open `index.html` in a browser from disk (no server). The header
   counts read "10 shipped projects" and 10 entries render, ranked
   `#1` to `#10`, matching the Node output above.
2. Keyboard only: Tab reaches every link with a visible focus outline.
3. Narrow the window to phone width (about 360px): entries stack in one
   column with no horizontal scrolling and no clipped text.
4. Spot-check one combined score by hand from the four axis scores on
   its entry using the formula above.

## Files

- `index.html` — the page: markup, the `PROJECTS` data array, and the
  ranking/rendering script. Styling is the shared `../assets/site.css`.
- `README.md` — this file.
