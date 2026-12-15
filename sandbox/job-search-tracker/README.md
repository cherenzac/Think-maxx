# Job Search Tracker

Track applications with company, role, stage, next action, and due date. Stored in browser local storage only. Overdue next actions are flagged. Export and restore a JSON backup. Sample data is mock and labeled.

Open `index.html` in a browser, or use the published ThinkMax page. It
runs fully offline. No account, no upload, no telemetry, no API key.

## Try it

1. Load the mock sample. Stage counts update and one next action shows overdue.
2. Advance a stage. Counts move with it.
3. Add an application. It appears in the list and survives a page reload.
4. Download the backup, clear all, restore from the file. The same list returns.
5. Delete asks first.

## Limits

One browser, one list. Clearing browser data clears the tracker, so keep the JSON backup. No resume tools, job boards, or sync.

## Tests

```
python3 test_skydive_tools.py
```

Run from the sandbox folder, one level up from this tool. The suite extracts each tool's core logic,
runs the acceptance cases under Node, and checks every page for its
content security policy, canonical URL, and absence of external
resources. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying job-tracker workflows. Behavior studied, implementation original. No copied code,
assets, or branding.
