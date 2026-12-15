#!/usr/bin/env python3
"""Tests for lint_commit. Run: python3 test_lint_commit.py"""
import subprocess, sys
from lint_commit import lint

CASES = [
    ("Add retry backoff to the uploader", 0, 0),
    ("fix: stop the parser dropping empty rows", 0, 0),
    ("wip stuff", 1, None),
    ("x" * 80, 1, None),
    ("Fixed the bug.", 0, 2),
    ("Add a thing\nBody without blank line", 1, None),
    ("Add a thing\n\nBody with a blank line first.", 0, 0),
    ("", 1, None),
]
failed = 0
for message, want_errors, want_warnings in CASES:
    errors, warnings = lint(message)
    ok = len(errors) == want_errors and (want_warnings is None or len(warnings) == want_warnings)
    print(("PASS" if ok else "FAIL"), repr(message[:40]), "errors=%d warnings=%d" % (len(errors), len(warnings)))
    failed += 0 if ok else 1
# CLI exit codes
for args, want in [(["Add a clear subject line"], 0), (["wip"], 1), ([], 2), (["--file", "/nonexistent/x.txt"], 2)]:
    got = subprocess.run([sys.executable, "lint_commit.py"] + args, capture_output=True, text=True).returncode
    print(("PASS" if got == want else "FAIL"), "cli", args, "exit", got)
    failed += 0 if got == want else 1
print("ALL PASS" if not failed else "%d FAILED" % failed)
sys.exit(1 if failed else 0)
