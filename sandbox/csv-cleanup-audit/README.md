# CSV Cleanup with Audit

Dedupe CSV rows by a chosen key column. First record per trimmed key is kept, blank keys are always retained, quoted commas and line breaks survive, and an audit CSV lists every removed row with its reason. Counts reconcile.

Open `index.html` in a browser, or use the published ThinkMax page. It
runs fully offline. No account, no upload, no telemetry, no API key.

## Try it

1. Load the sample CSV and clean by email. Six rows in, four kept, two removed.
2. Both blank-email rows survive. Blank is not a duplicate of blank.
3. The quoted note with a comma survives in the cleaned file.
4. Download the audit. Removed rows carry their original row numbers and reasons.

## Limits

One key column at a time. Formula-looking cells are flagged in the audit and preserved as text; inspect unknown data before opening it in a spreadsheet.

## Tests

```
python3 test_skydive_tools.py
```

Run from the sandbox folder, one level up from this tool. The suite extracts each tool's core logic,
runs the acceptance cases under Node, and checks every page for its
content security policy, canonical URL, and absence of external
resources. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying spreadsheet duplicate-removal workflows. Behavior studied, implementation original. No copied code,
assets, or branding.
