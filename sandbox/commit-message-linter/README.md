# Commit Message Linter

Checks a commit message against a small style guide and explains each
violation in plain words. One Python file, no dependencies.

Part of [ThinkMax](../index.html), daily AI experiments built in the open.

## Run it

```sh
python3 lint_commit.py "Add retry backoff to the uploader"
python3 lint_commit.py --file message.txt
echo "Fix the parser" | python3 lint_commit.py -
python3 test_lint_commit.py
```

## The rules

- Subject at most 72 characters (error), at least 10 (warning), no trailing period.
- Capital first word, or a type prefix: `feat:`, `fix:`, `docs:`,
  `chore:`, `refactor:`, `test:`, `perf:`, `build:`, `ci:`, `style:`.
- Imperative mood. "Add", not "Added" or "Adding".
- No placeholders in the subject: wip, todo, fixme, xxx, temp, asdf, misc.
- Blank line between subject and body. Body lines wrap at 100.

## Exit codes

0 means clean or warnings only. 1 means errors. 2 means usage or file
error. Findings print to stdout, usage errors to stderr, so it drops
into a `commit-msg` hook as-is.

## Why

Agents write a lot of commit messages now. A linter that explains
itself in one plain line per finding teaches the style faster than a
style guide nobody opens.
