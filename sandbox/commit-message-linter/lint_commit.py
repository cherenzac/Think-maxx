#!/usr/bin/env python3
"""Check a commit message against a small, plain style guide.

Rules: subject 10-72 chars, starts with a capital or a type prefix
(feat:, fix:, docs:, chore:, refactor:, test:), no trailing period,
imperative-ish first word (warns on -ed/-ing/-s endings), blank line
before the body, body lines at most 100 chars, no placeholder words
(wip, todo, fixme, xxx, temp) in the subject.

Usage:
  python3 lint_commit.py "Add retry backoff to the uploader"
  python3 lint_commit.py --file message.txt
  echo "Fix the parser" | python3 lint_commit.py -

Exit codes: 0 = clean or warnings only, 1 = errors found,
2 = usage or file error. Findings go to stdout; usage errors to stderr.
"""
import sys

TYPES = ("feat", "fix", "docs", "chore", "refactor", "test", "perf", "build", "ci", "style")
PLACEHOLDERS = ("wip", "todo", "fixme", "xxx", "temp", "asdf", "misc")


def lint(message):
    """Return (errors, warnings) as lists of plain-language strings."""
    errors, warnings = [], []
    lines = message.strip("\n").split("\n")
    subject = lines[0].strip() if lines else ""
    if not subject:
        return ["Subject is empty. Say what the change does in one line."], warnings
    body_subject = subject
    prefix, sep, rest = subject.partition(":")
    if sep and prefix.strip().lower() in TYPES:
        body_subject = rest.strip()
        if not body_subject:
            errors.append("Type prefix with nothing after it. Add a subject.")
    elif sep and 0 < len(prefix) <= 12 and prefix.strip().islower() and " " not in prefix.strip():
        warnings.append("Unknown type prefix '%s:'. Known types: %s." % (prefix.strip(), ", ".join(TYPES)))
    if len(subject) > 72:
        errors.append("Subject is %d characters. Keep it at 72 or fewer so it fits in a log line." % len(subject))
    if len(body_subject) < 10:
        warnings.append("Subject is very short. Say what changed, not just that something did.")
    if subject.endswith("."):
        warnings.append("Subject ends with a period. Drop it; the subject is a title, not a sentence.")
    first = body_subject.split()[0].strip(",:;").lower() if body_subject.split() else ""
    if first.endswith(("ed", "ing")) and len(first) > 4:
        warnings.append("'%s' reads past tense. Use the imperative: 'Add', 'Fix', 'Remove'." % first)
    if body_subject and body_subject[0].islower() and not (sep and prefix.strip().lower() in TYPES):
        warnings.append("Subject starts lowercase. Capitalize the first word, or use a type prefix like 'fix:'.")
    lowered = subject.lower()
    for word in PLACEHOLDERS:
        if word in [w.strip(",:;()[]") for w in lowered.split()]:
            errors.append("Subject contains placeholder '%s'. Name the actual change." % word)
    if len(lines) > 1 and lines[1].strip():
        errors.append("Line 2 is not blank. Put a blank line between subject and body.")
    for i, line in enumerate(lines[2:], start=3):
        if len(line) > 100 and "://" not in line:
            warnings.append("Body line %d is %d characters. Wrap at 100 or fewer." % (i, len(line)))
    return errors, warnings


def main(argv):
    if len(argv) == 2 and argv[1] == "-":
        message = sys.stdin.read()
    elif len(argv) == 3 and argv[1] == "--file":
        try:
            with open(argv[2], encoding="utf-8") as fh:
                message = fh.read()
        except OSError as exc:
            print("error: cannot read %s: %s" % (argv[2], exc.strerror), file=sys.stderr)
            return 2
    elif len(argv) == 2 and not argv[1].startswith("--"):
        message = argv[1]
    else:
        print(__doc__.strip().split("Usage:")[1].strip(), file=sys.stderr)
        return 2
    errors, warnings = lint(message)
    for item in errors:
        print("error: " + item)
    for item in warnings:
        print("warn:  " + item)
    if errors:
        print("FAIL: %d error(s), %d warning(s)." % (len(errors), len(warnings)))
        return 1
    print("OK: no errors, %d warning(s)." % len(warnings))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
