#!/usr/bin/env python3
"""Acceptance tests for the Skydive Lab standalone tools.

Run from this sandbox folder: python3 test_skydive_tools.py
Extracts each tool's core logic from its index.html, runs acceptance
cases under Node, syntax-checks every page script, and checks each page
for CSP, canonical URL, and no external resources. Exit 0 means pass.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
TOOLS = [
    "screen-diff", "sop-recorder", "tab-archive", "screenshot-redactor",
    "meeting-receipt", "caption-shift", "batch-resize",
    "csv-cleanup-audit", "job-search-tracker",
]

CASES = {
    "screen-diff": """
const a = new Uint8ClampedArray([10,10,10,255, 20,20,20,255]);
const same = comparePixels(a, a, 2, 1, 16);
console.assert(same.count === 0, "identical zero");
const b = new Uint8ClampedArray([10,10,10,255, 250,20,20,255]);
const one = comparePixels(a, b, 2, 1, 16);
console.assert(one.count === 1 && one.coords[0].x === 1 && one.coords[0].y === 0, "one pixel coords");
const below = comparePixels(a, new Uint8ClampedArray([20,10,10,255, 20,20,20,255]), 2, 1, 16);
console.assert(below.count === 0, "below threshold");
console.assert(one.bbox.minX === 1 && one.bbox.maxX === 1, "bbox");
""",
    "sop-recorder": """
const md = guideMarkdown("Guide", [{title:"Open",text:"Click it.",imageName:"a.png"}], "2026-12-15");
console.assert(md.includes("## 1. Open") && md.includes("Screenshot: a.png"), "markdown");
const moved = moveStep([{title:"a"},{title:"b"}], 1, -1);
console.assert(moved[0].title === "b", "move up");
console.assert(moveStep([{title:"a"}], 0, -1)[0].title === "a", "move clamp");
""",
    "tab-archive": """
const r = buildArchive([
  "https://example.com/article?utm_source=x",
  "https://example.com/article",
  "https://example.org/guide/",
  "not a link",
  "https://example.org/guide#part"
].join("\\n"));
console.assert(r.links.length === 2, "two kept " + JSON.stringify(r));
console.assert(r.duplicates === 2 && r.invalid === 1, "counts");
console.assert(normalizeUrl("javascript:alert(1)") === null, "reject scheme");
""",
    "screenshot-redactor": """
const box = clampBox({x:-10,y:5,w:100,h:50}, 80, 40);
console.assert(box.x === 0 && box.w === 80 && box.h === 35, "clamp " + JSON.stringify(box));
const rev = clampBox({x:50,y:30,w:-20,h:-10}, 80, 40);
console.assert(rev.x === 30 && rev.y === 20 && rev.w === 20 && rev.h === 10, "reverse drag");
""",
    "meeting-receipt": """
const p = parseMeeting("Alex: We decided to ship on Friday. " +
  "Sam will own the release notes by Thursday. What about pricing?");
console.assert(p.decisions.length === 1, "one decision " + JSON.stringify(p));
console.assert(p.actions.length === 1 && p.actions[0].owner === "Sam" &&
  p.actions[0].due === "Thursday", "owner and due");
console.assert(p.questions.length === 1, "one question");
const md = receiptMarkdown(p, "2026-12-15");
console.assert(md.includes("## Decisions") && md.includes("owner: Sam"), "markdown");
const none = parseMeeting("We talked about many things today.");
console.assert(none.decisions.length === 0, "no invented decisions");
""",
    "caption-shift": """
const srt = "1\\n00:00:59,800 --> 00:01:02,000\\nHello.\\n\\n" +
            "2\\n00:01:03,500 --> 00:01:06,000\\nWorld.\\n";
const shifted = shiftSrt(srt, 500);
console.assert(shifted.ok && shifted.output.includes("00:01:00,300"), "59.8 + 500ms");
console.assert(shifted.output.includes("Hello."), "text survives");
const negative = shiftSrt(srt, -70000);
console.assert(!negative.ok && negative.negative.length === 2, "negative rejected");
const bad = shiftSrt("1\\nnot a time --> also not\\nHello.\\n", 500);
console.assert(!bad.ok && bad.errors.length === 1, "malformed reported");
console.assert(parseTimestamp("00:01:00,300") === 60300, "parse");
""",
    "batch-resize": """
const wide = resizedSize(400, 200, 200);
console.assert(wide.width === 200 && wide.height === 100 && wide.changed, "400x200 to 200x100");
const tiny = resizedSize(20, 20, 200);
console.assert(tiny.width === 20 && !tiny.changed, "never upscale");
""",
    "csv-cleanup-audit": """
const rows = parseCsv('email,name,note\\nalex@example.com,Alex,First\\n' +
  'alex@example.com,Alex again,Dup\\n,No email,Blank\\n,No email two,Blank again\\n' +
  'sam@example.com,Sam,"Quoted, with comma"\\n');
console.assert(rows.length === 6, "parsed rows " + rows.length);
console.assert(rows[5][2] === "Quoted, with comma", "quoted comma survives");
const r = dedupeCsv(rows, 0);
console.assert(r.kept.length === 5, "header plus four kept " + r.kept.length);
console.assert(r.removed.length === 1 && r.totalIn === 5, "counts reconcile");
console.assert(toCsv(r.kept).includes('"Quoted, with comma"'), "export quoting");
""",
    "job-search-tracker": """
const items = [
  {company:"A", role:"PM", stage:"Applied", next:"x", due:"2026-12-14"},
  {company:"B", role:"PM", stage:"Loop", next:"y", due:"2026-12-20"},
  {company:"C", role:"PM", stage:"Closed", next:"z", due:"2026-12-01"}
];
const counts = stageCounts(items);
console.assert(counts["Applied"] === 1 && counts["Loop"] === 1, "stage counts");
console.assert(isOverdue(items[0], "2026-12-15") === true, "overdue flagged");
console.assert(isOverdue(items[1], "2026-12-15") === false, "future not overdue");
console.assert(isOverdue(items[2], "2026-12-15") === false, "closed not overdue");
""",
}

failures = []


def check(name, condition):
    print(("PASS " if condition else "FAIL ") + name)
    if not condition:
        failures.append(name)


for slug in TOOLS:
    folder = HERE / slug
    html = (folder / "index.html").read_text(encoding="utf-8")
    check(slug + " CSP", "Content-Security-Policy" in html)
    check(slug + " canonical",
          f"https://cherenzac.github.io/Think-maxx/sandbox/{slug}/" in html)
    check(slug + " no external script", "<script src" not in html)
    check(slug + " no http links", "http://" not in html)
    check(slug + " one h1", html.count("<h1>") == 1)
    check(slug + " README exists", (folder / "README.md").exists())
    for banned in ["delve", "seamless", "game-changer"]:
        check(slug + " no filler " + banned, banned not in html.lower())

    script = re.search(r"<script>(.*)</script>", html, re.S)
    check(slug + " script found", script is not None)
    if script:
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tmp:
            tmp.write(script.group(1))
            tmp_path = tmp.name
        result = subprocess.run(["node", "--check", tmp_path],
                                capture_output=True, text=True)
        check(slug + " script syntax", result.returncode == 0)
        if result.returncode != 0:
            print(result.stderr, file=sys.stderr)

    core = re.search(r"/\* CORE START \*/(.*?)/\* CORE END \*/", html, re.S)
    check(slug + " core found", core is not None)
    if core and slug in CASES:
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tmp:
            tmp.write(core.group(1) + CASES[slug] +
                      "\nconsole.log('cases ok');\n")
            tmp_path = tmp.name
        result = subprocess.run(["node", tmp_path],
                                capture_output=True, text=True)
        ok = result.returncode == 0 and "cases ok" in result.stdout \
            and "Assertion failed" not in result.stderr
        check(slug + " acceptance cases", ok)
        if not ok:
            print(result.stdout, result.stderr, file=sys.stderr)

print()
if failures:
    print("FAILED:", ", ".join(failures))
    sys.exit(1)
print(f"All {len(TOOLS)} Skydive Lab tools passed.")
