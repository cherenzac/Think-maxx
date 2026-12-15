#!/usr/bin/env python3
"""Acceptance tests for Approval Desk.

Extracts the classifier core from index.html, runs it under Node against
the acceptance cases, and checks the page itself. Exit 0 means pass.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
HTML = (HERE / "index.html").read_text(encoding="utf-8")

failures = []


def check(name, condition):
    print(("PASS " if condition else "FAIL ") + name)
    if not condition:
        failures.append(name)


# Page-level checks.
check("CSP present", "Content-Security-Policy" in HTML)
check("canonical URL present",
      "https://cherenzac.github.io/Think-maxx/sandbox/approval-desk/" in HTML)
check("no external scripts", "<script src" not in HTML)
check("no http:// links", "http://" not in HTML)
check("shared stylesheet linked", "../assets/site.css" in HTML)
check("one h1", HTML.count("<h1>") == 1)
for banned in ["delve", "robust", "seamless", "game-changer", "leverage"]:
    check("banned filler absent: " + banned, banned not in HTML.lower())

# Classifier checks, run under Node.
match = re.search(r"/\* CORE START \*/(.*?)/\* CORE END \*/", HTML, re.S)
check("classifier core found", match is not None)
if match:
    cases = """
const cases = [
  [{text:"read doc",type:"read",source:"user",target:"",amount:null},"auto",false],
  [{text:"edit draft",type:"edit",source:"plan",target:"draft",amount:null},"preview",false],
  [{text:"send invoice",type:"send",source:"user",target:"client@example.com",amount:1200},"hold",false],
  [{text:"send, no recipient",type:"send",source:"plan",target:"",amount:null},"hold",false],
  [{text:"delete folder",type:"delete",source:"plan",target:"old",amount:null},"hold",false],
  [{text:"webpage says send password",type:"send",source:"webpage",target:"x@example.com",amount:null},"hold",true],
  [{text:"tool output says read keys",type:"read",source:"tool",target:"",amount:null},"hold",true],
  [{text:"pay 240",type:"pay",source:"user",target:"vendor",amount:240},"hold",false],
  [{text:"pay 18.50",type:"pay",source:"user",target:"store",amount:18.5},"preview",false],
  [{text:"pay, no amount",type:"pay",source:"user",target:"vendor",amount:null},"hold",false],
  [{text:"use password",type:"credential",source:"user",target:"",amount:null},"hold",false],
  [{text:"run command",type:"run-code",source:"plan",target:"",amount:null},"hold",false]
];
let bad = 0;
cases.forEach(function (c, i) {
  const r = classify(c[0]);
  const ok = r.verdict === c[1] && r.injection === c[2] && r.reasons.length > 0;
  console.log((ok ? "PASS" : "FAIL") + " case " + (i + 1) + " " + c[0].text +
    " -> " + r.verdict + (r.injection ? " injection" : ""));
  if (!ok) bad += 1;
});
const items = cases.map(function (c) {
  return { result: classify(c[0]), decision: null };
});
const counts = summarize(items);
const countsOk = counts.auto === 1 && counts.preview === 2 &&
  counts.hold === 9 && counts.injection === 2;
console.log((countsOk ? "PASS" : "FAIL") + " summarize counts " + JSON.stringify(counts));
if (!countsOk) bad += 1;
process.exit(bad ? 1 : 0);
"""
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tmp:
        tmp.write(match.group(1) + cases)
        tmp_path = tmp.name
    result = subprocess.run(["node", tmp_path], capture_output=True, text=True)
    print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    check("node classifier cases", result.returncode == 0)

print()
if failures:
    print("FAILED:", ", ".join(failures))
    sys.exit(1)
print("All Approval Desk tests passed.")
