# Tab Archive

Paste links, normalize and deduplicate them, export a plain-text backup, restore it in a fresh browser, and search the list. Tracking parameters, fragments, and trailing slashes do not create false duplicates.

Open `index.html` in a browser, or use the published ThinkMax page. It
runs fully offline. No account, no upload, no telemetry, no API key.

## Try it

1. Load the sample. Five lines become two links; duplicates and the invalid line are counted.
2. Download the backup. It is plain text, one link per line.
3. Restore from that file. The same two links come back.
4. Search for example.org. Only matching links show.

## Limits

Manual input only; it cannot see or close your real tabs, and it cannot recover tabs that were never exported. Links can contain private tokens. Treat backups as sensitive.

## Tests

```
python3 test_skydive_tools.py
```

Run from the sandbox folder, one level up from this tool. The suite extracts each tool's core logic,
runs the acceptance cases under Node, and checks every page for its
content security policy, canonical URL, and absence of external
resources. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying tab-collapse and session-restore workflows. Behavior studied, implementation original. No copied code,
assets, or branding.
