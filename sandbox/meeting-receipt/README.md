# Meeting Receipt

Paste a transcript. Local patterns extract decisions, actions with owners and weekday due dates, and open questions. Copy or download the receipt as Markdown. Uncertain owners are marked unassigned, never guessed.

Open `index.html` in a browser, or use the published ThinkMax page. It
runs fully offline. No account, no upload, no telemetry, no API key.

## Try it

1. Load the sample transcript. Two decisions, two actions, two open questions appear.
2. Check Sam owns release notes due Thursday, Jordan follows up due Monday.
3. Copy Markdown and paste it anywhere. It matches the receipt.
4. Paste a transcript with no decisions. It says none recorded instead of inventing any.

## Limits

Pattern matching, not understanding. It misses decisions phrased unusually and cannot resolve relative dates beyond weekday names. No recording, transcription, or speaker identification.

## Tests

```
python3 test_skydive_tools.py
```

Run from the sandbox folder, one level up from this tool. The suite extracts each tool's core logic,
runs the acceptance cases under Node, and checks every page for its
content security policy, canonical URL, and absence of external
resources. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying meeting-notes workflows. Behavior studied, implementation original. No copied code,
assets, or branding.
